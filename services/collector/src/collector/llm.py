"""
여러 무료 LLM 제공자를 순환 + 폴백으로 호출한다.
제공자 목록은 providers.yaml 에서 관리한다.
"""

import json
import os
import re
import time
from dataclasses import dataclass
from datetime import date

import httpx
import yaml

from . import config

_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)


@dataclass
class Provider:
    name: str
    base_url: str
    key_env: str
    models: list[str]
    json_mode: bool = True
    # 채점(하루 한 번)에 쓸 모델. None 이면 models 를 쓰고, [] 이면 채점에서 이 제공자를 건너뛴다
    scoring_models: list[str] | None = None

    def models_for(self, scoring: bool) -> list[str]:
        if scoring and self.scoring_models is not None:
            return self.scoring_models
        return self.models

    @property
    def raw_key(self) -> str:
        return os.environ.get(self.key_env, "").strip()

    @property
    def key_ok(self) -> bool:
        """복사 실수 등으로 공백·한글이 섞인 키는 쓰지 않는다."""
        k = self.raw_key
        return bool(k) and k.isascii() and " " not in k

    @property
    def api_key(self) -> str:
        return self.raw_key if self.key_ok else ""


class LLMError(Exception):
    def __init__(self, message: str, retryable: bool = False, status: int | None = None):
        super().__init__(message)
        # 잠깐 뒤 같은 모델로 다시 하면 풀릴 수 있는 실패 (서버 과부하 5xx, 빈 응답, 깨진 JSON)
        self.retryable = retryable
        self.status = status


RETRYABLE_STATUS = {500, 502, 503, 504}
TRANSIENT_STATUS = RETRYABLE_STATUS | {429}  # 서버 과부하·한도 초과. 보통 몇 분 안에 풀린다
COOLDOWN_SECONDS = 60
GEMINI_REQUEST_INTERVAL = 13  # 동일 모델 요청을 분당 5회 이하로 분산


def load_providers() -> list[Provider]:
    with open(config.PROVIDERS_FILE, encoding="utf-8") as f:
        return [Provider(**p) for p in yaml.safe_load(f)["providers"]]


def available_providers() -> list[Provider]:
    return [p for p in load_providers() if p.api_key]


def rotation_order(day: str, providers: list[Provider], offset: int = 0) -> list[Provider]:
    """
    날짜에 따라 시작 제공자를 바꾼다. 나머지는 원래 순서대로 폴백.
    offset: 같은 날 여러 번 부를 때(항목별 상세) 시작 제공자를 한 칸씩 밀어 한 곳에 몰리지 않게 한다.
    """
    if not providers:
        return []
    start = (date.fromisoformat(day).toordinal() + offset) % len(providers)
    return providers[start:] + providers[:start]


def extract_json(text: str) -> dict:
    """
    코드펜스나 앞뒤 설명이 붙은 응답에서도 JSON 객체를 꺼낸다.
    strict=False: 문자열 안에 줄바꿈 같은 제어 문자를 그대로 넣는 모델이 많아 허용한다
    """
    text = _FENCE_RE.sub("", text.strip())
    try:
        return json.loads(text, strict=False)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise
        return json.loads(text[start : end + 1], strict=False)


def chat_json(provider: Provider, model: str, system: str, user: str, timeout: float = 120) -> dict:
    payload = {
        "model": model,
        "temperature": 0.3,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    if provider.json_mode:
        payload["response_format"] = {"type": "json_object"}

    resp = httpx.post(
        f"{provider.base_url.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {provider.api_key}"},
        json=payload,
        timeout=timeout,
    )
    if resp.status_code >= 400:
        raise LLMError(
            f"HTTP {resp.status_code}: {resp.text[:200]}",
            retryable=resp.status_code in RETRYABLE_STATUS,
            status=resp.status_code,
        )

    content = resp.json()["choices"][0]["message"].get("content") or ""
    if not content.strip():
        raise LLMError("빈 응답", retryable=True)
    try:
        return extract_json(content)
    except json.JSONDecodeError as e:
        raise LLMError(f"JSON 파싱 실패: {e}", retryable=True) from e


def list_models(provider: Provider) -> list[str]:
    """제공자가 지금 이 키로 제공하는 모델 id 목록 (providers.yaml 에 넣을 이름 확인용)"""
    resp = httpx.get(
        f"{provider.base_url.rstrip('/')}/models",
        headers={"Authorization": f"Bearer {provider.api_key}"},
        timeout=30,
    )
    resp.raise_for_status()
    # Gemini 는 "models/gemini-..." 형태로 준다. providers.yaml 에는 접두사 없이 쓴다
    return sorted(str(m.get("id", "")).removeprefix("models/") for m in resp.json().get("data", []))


def run_with_fallback(
    day: str,
    system: str,
    user: str,
    validate,
    scoring: bool = False,
    timeout: float = 120,
    offset: int = 0,
    retries: int = 0,
    retry_wait: float = 60,
    unavailable: set[str] | None = None,
    validate_with_label: bool = False,
    last_request: dict[str, float] | None = None,
    cooldown: dict[str, float] | None = None,
) -> tuple[dict, str]:
    """
    제공자·모델을 차례로 시도해 첫 성공 결과를 돌려준다.
    validate(data) 가 예외를 던지면 실패로 보고 다음으로 넘어간다.
    scoring=True (선별 채점): 날짜 순환 없이 providers.yaml 순서대로, scoring_models 를 쓴다.
      채점 기준이 날마다 흔들리지 않게 하려는 것이다.
    scoring=False (상세 작성 등): Gemini 우선, 다른 제공자는 날짜 + offset 에 따라 순환한다.
    retries: 일시적 실패(LLMError.retryable)면 retry_wait 초 쉬고 같은 모델로 최대 이만큼 더 시도한다.
      한도 초과(429)·시간 초과는 기다려도 잘 안 풀려 바로 다음 모델로 넘어간다.
    unavailable: 실패한 모델을 모아 두는 집합. 여기 든 모델은 다음 호출에서 건너뛴다.
    cooldown: 주면 5xx·429 로 실패한 모델은 unavailable 대신 여기에 넣어 COOLDOWN_SECONDS 동안만 쉬게 한다
      (여러 번 부르는 상세 작성에서 일시적 과부하 한 번에 그날 남은 호출 전부를 잃지 않게).
    반환: (data, "provider/model")
    """
    providers = available_providers()
    if unavailable is None:
        unavailable = set()
    # Gemini를 먼저 사용하되 상세 작성의 다른 제공자 순서는 분산한다.
    rotated = rotation_order(day, providers, offset)
    order = providers if scoring else sorted(rotated, key=lambda provider: provider.name != "gemini")
    if not order:
        raise LLMError(
            "사용 가능한 LLM 제공자가 없습니다. .env 또는 GitHub Secrets 에 API 키를 하나 이상 넣으세요."
        )

    errors = []
    for provider in order:
        for model in provider.models_for(scoring):
            label = f"{provider.name}/{model}"
            if label in unavailable or (cooldown and cooldown.get(label, 0) > time.monotonic()):
                continue
            for attempt in range(retries + 1):
                try:
                    if last_request is not None and provider.name == "gemini":
                        if label in last_request:
                            delay = GEMINI_REQUEST_INTERVAL - (time.monotonic() - last_request[label])
                            if delay > 0:
                                time.sleep(delay)
                        last_request[label] = time.monotonic()
                    data = chat_json(provider, model, system, user, timeout=timeout)
                    if not isinstance(data, dict):
                        raise ValueError("JSON 객체가 아님")
                    if validate_with_label:
                        validate(data, label)
                    else:
                        validate(data)
                    print(f"  [ok]   {label}")
                    return data, label
                except Exception as e:
                    msg = str(e).replace("\n", " ")[:160]
                    again = attempt < retries and getattr(e, "retryable", False)
                    print(f"  [fail] {label}: {msg}" + (f" → {retry_wait:.0f}초 뒤 다시 시도" if again else ""))
                    if not again:
                        status = getattr(e, "status", None)
                        if cooldown is not None and status in TRANSIENT_STATUS:
                            cooldown[label] = time.monotonic() + COOLDOWN_SECONDS
                        elif status in TRANSIENT_STATUS | {401, 403, 404} or isinstance(e, httpx.TransportError):
                            unavailable.add(label)
                        break
                    time.sleep(retry_wait)
            errors.append(label)

    attempted = ", ".join(errors) or "시도 가능한 모델 없음"
    raise LLMError(f"채점/작성에 성공한 모델 없음: {attempted}")
