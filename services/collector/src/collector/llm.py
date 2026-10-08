"""
여러 무료 LLM 제공자를 순환 + 폴백으로 호출한다.
제공자 목록은 providers.yaml 에서 관리한다.
"""

import json
import os
import re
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
    pass


def load_providers() -> list[Provider]:
    with open(config.PROVIDERS_FILE, encoding="utf-8") as f:
        return [Provider(**p) for p in yaml.safe_load(f)["providers"]]


def available_providers() -> list[Provider]:
    return [p for p in load_providers() if p.api_key]


def rotation_order(day: str, providers: list[Provider]) -> list[Provider]:
    """날짜에 따라 시작 제공자를 바꾼다. 나머지는 원래 순서대로 폴백."""
    if not providers:
        return []
    start = date.fromisoformat(day).toordinal() % len(providers)
    return providers[start:] + providers[:start]


def extract_json(text: str) -> dict:
    """코드펜스나 앞뒤 설명이 붙은 응답에서도 JSON 객체를 꺼낸다."""
    text = _FENCE_RE.sub("", text.strip())
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise
        return json.loads(text[start : end + 1])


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
        raise LLMError(f"HTTP {resp.status_code}: {resp.text[:200]}")

    content = resp.json()["choices"][0]["message"].get("content") or ""
    try:
        return extract_json(content)
    except json.JSONDecodeError as e:
        raise LLMError(f"JSON 파싱 실패: {e}") from e


def run_with_fallback(day: str, system: str, user: str, validate) -> tuple[dict, str]:
    """
    순환 순서대로 제공자·모델을 시도해 첫 성공 결과를 돌려준다.
    validate(data) 가 예외를 던지면 실패로 보고 다음으로 넘어간다.
    반환: (data, "provider/model")
    """
    order = rotation_order(day, available_providers())
    if not order:
        raise LLMError(
            "사용 가능한 LLM 제공자가 없습니다. .env 또는 GitHub Secrets 에 API 키를 하나 이상 넣으세요."
        )

    errors = []
    for provider in order:
        for model in provider.models:
            label = f"{provider.name}/{model}"
            try:
                data = chat_json(provider, model, system, user)
                validate(data)
                print(f"  [ok]   {label}")
                return data, label
            except Exception as e:
                msg = str(e).replace("\n", " ")[:160]
                print(f"  [fail] {label}: {msg}")
                errors.append(label)

    raise LLMError(f"모든 제공자 실패: {', '.join(errors)}")
