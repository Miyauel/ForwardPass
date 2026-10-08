---
title: Strata, 125B Qwen3.8-Flash-Next를 12GB GPU 게이밍 PC에서 실행
date: '2026-10-04'
url: https://github.com/Niko1221/Strata
source: GitHub
summary: 오픈소스 추론 엔진 Strata가 1,250억 파라미터 MoE 모델 Qwen3.8-Flash-Next를 VRAM 12GB 이상 일반
  PC에서 돌린다. 자주 쓰는 전문가는 GPU에, 나머지는 RAM과 CPU에 나누고 추측 디코딩을 더해 RTX 5070에서 초당 94토큰을 냈다고
  밝혔다.
tags:
- open-source
- inference
- local-llm
by: claude
detailBy: claude
image: https://opengraph.githubassets.com/d4085e05692ab6707d6870a38423fa4cc30c369e4372654129488e4c4e53f78c/Niko1221/Strata
---

## 핵심 내용
- Strata는 Qwen3.8-Flash-Next를 Windows·Linux PC에서 실행하는 MIT 라이선스 오픈소스 엔진이다. 요구 사양은 VRAM 12GB 이상의 NVIDIA·AMD GPU, RAM 32GB 이상, 디스크 약 80GB다
- 모델은 24,576개의 작은 전문가로 이뤄져 토큰마다 10개만 쓴다. GPU에는 자주 쓰이는 전문가 수천 개를, RAM에는 전체를 두고 CPU가 나머지를 동시에 계산한다. 작은 보조 모델이 다음 토큰을 추측하고 큰 모델이 한 번에 검증해 같은 답을 1.6~1.8배 빨리 낸다
- 자체 측정에서 RTX 5070 12GB·RAM 64GB, Q2_0 기준 답변 생성 초당 94토큰, 입력 처리 초당 2,650토큰을 기록했다. IQ3_S는 각각 53, 1,620토큰이었고 RX 9070 XT 16GB에서는 Q2_0 기준 60토큰을 냈다. README는 RTX 3090(24GB)이면 초당 약 100~140토큰을 예상한다
- 코딩용 Coder 변형은 전문가 절반을 제거해 RAM 32GB에 들어가며, 제작자 측정으로 전체 모델 SWE-bench Verified 점수의 91%를 유지한다. 다만 코드 외 작업과 한국어 등 CJK 텍스트에는 약하다
- http://127.0.0.1:8080/v1 의 OpenAI 호환 API, /v1/messages 의 Anthropic 호환 API, /v1/responses 를 제공해 Claude Code(ANTHROPIC_BASE_URL)·Codex CLI 등을 연결할 수 있고 MCP 서버로 설치·시작·중지도 지원한다

## 주요 수치

**제작자 측정 속도 (짧은 대화 답변 생성 / 32K 토큰 프롬프트 처리)**

| 양자화 크기 | RTX 5070 답변 생성 | RTX 5070 입력 처리 | RX 9070 XT 답변 생성 | RX 9070 XT 입력 처리 |
|---|---|---|---|---|
| Q2_0 | 94 tokens/s | 2,650 tokens/s | 60 tokens/s | 1,160 tokens/s |
| IQ2_XS | 79 tokens/s | 2,090 tokens/s | 52 tokens/s | 1,110 tokens/s |
| IQ3_XXS | 62 tokens/s | 1,750 tokens/s | — | — |
| IQ3_S | 53 tokens/s | 1,620 tokens/s | — | — |
| Coder | 55 tokens/s | 2,180 tokens/s | 44 tokens/s | 1,420 tokens/s |

측정 PC는 NVIDIA RTX 5070 (12 GB)·Ryzen 5 7600·64 GB RAM, AMD RX 9070 XT (16 GB)·Ryzen 9 3900X·47 GB RAM이다. NVIDIA 측정은 Q2_0이 엔진 0.1.36, 나머지가 0.1.26 기준이다.

**RAM 용량별 권장 크기**

| RAM | 권장 | 이유 |
|---|---|---|
| 32 GB | Coder | 32 GB에 들어가고 코드용으로 만들어짐 (24 GB 그래픽카드면 Q2_0·IQ2_XS도 가능) |
| 48 GB | IQ2_XS (가장 빠른 것은 Q2_0) | 더 큰 크기는 들어가지 않음 |
| 64 GB | IQ2_XS (권장), 또는 IQ3_XXS / IQ3_S | 모든 크기가 들어감. IQ3_S가 가장 좋지만 가장 느림 |
| 96 GB 이상 | IQ3_S, 또는 Unsloth UD-IQ4_XS (~4-bit) | 다른 프로그램을 띄워 둔 채 가장 큰 크기까지 여유 |

## 왜 중요한가
수백 GB 그래픽 메모리가 필요하던 대형 MoE 모델을 GPU·RAM·SSD에 나눠 게이밍 PC에서 실용 속도로 돌릴 수 있게 됐다. 기존 코딩 에이전트를 API 주소만 바꿔 로컬 모델에 붙일 수 있어, 데이터를 외부로 보내지 않는 개발 환경을 구성하려는 팀에 현실적인 선택지가 된다.

> 출처: GitHub README와 GeekNews 정리(https://news.hada.io/topic?id=34761)를 바탕으로 정리했다.
