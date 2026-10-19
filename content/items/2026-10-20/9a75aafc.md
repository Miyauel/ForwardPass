---
title: 'headroom: 에이전트 도구 출력과 로그 토큰을 최대 95% 줄이는 라이브러리'
date: '2026-10-20'
url: https://github.com/headroomlabs-ai/headroom
source: GitHub Trending
summary: 코딩 에이전트의 도구 실행 결과, RAG 청크, 방대한 JSON 로그를 LLM 컨텍스트에 전달하기 전 압축하는 오픈소스 도구 headroom이
  공개되었습니다. 의미 손실 없이 코딩 에이전트 토큰을 20%, 구조화된 JSON 데이터는 최대 95%까지 줄여 문맥 한도 초과와 비용을 방지합니다.
tags:
- open-source
- tooling
- agent
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://opengraph.githubassets.com/7684e911c6512f7c4cbb472b44ccb01292331e4d6f331c28dc4e44a4c388587e/headroomlabs-ai/headroom
---

## 핵심 내용
- Headroom은 AI 에이전트가 읽는 도구 출력, 로그, RAG 청크, 파일, 대화 기록 등을 LLM에 전달하기 전에 로컬에서 압축해 토큰 사용량을 크게 줄인다.
- Python·TypeScript 라이브러리 `compress(messages)`와 언어에 무관한 프록시 `headroom proxy --port 8787`를 제공해 코드 수정 없이 적용 가능하며, `headroom wrap <tool>` 명령으로 Claude, Codex, Grok 등 20여 개 에이전트를 손쉽게 감쌀 수 있다.
- 실제 시나리오에서 토큰 절감 비율은 21%~57%이며, 구조화된 JSON 로그는 최대 95%까지 압축한다. 압축 지연은 10K 토큰 기준 0.21 ms, 100K 토큰 기준 1.4 ms로 에이전트 전체 지연에 거의 영향을 주지 않는다.
- 정확도 평가에서 GSM8K 수학 벤치마크는 변동이 없고, TruthfulQA는 +0.03(통계적 유의미 차이 없음) 수준을 보이며, SQuAD v2·BFCL 도구 벤치마크에서도 97% 성공률을 유지한다.
- 압축된 원본은 로컬 캐시(CRR)로 보관돼 필요 시 `headroom_retrieve` 로 호출할 수 있어 원본 복원도 가능하고, 출력 토큰도 동일 방식으로 절감한다.

## 주요 수치
**시나리오별 토큰 절감**
| 시나리오 | 전 | 후 | 절감 |
|---|---|---|---|
| Code search (100 results) | 17,199 | 13,597 | **21%** |
| SRE incident debugging | 55,957 | 24,340 | **57%** |
| Codebase exploration | 58,801 | 33,895 | **42%** |
| GitHub issue triage | 46,067 | 32,429 | **30%** |

**벤치마크 정확도**
| Benchmark | Category | N | Baseline | Headroom | Delta |
|---|---|---|---|---|---|
| GSM8K | Math | 100 | 0.870 | 0.870 | ±0.000 |
| TruthfulQA | Factual | 100 | 0.530 | 0.560 | +0.030 |
| SQuAD v2 | QA | 100 | — | 97% | at 19% compression |
| BFCL | Tools | 100 | — | 97% | at 32% compression |

**지원 에이전트**
| Agent | headroom wrap | Notes |
|---|---|---|
| Claude Code | ✅ | `--memory`·`--code-graph`·`--1m`·`--tool-search` |
| Codex | ✅ | Claude와 메모리 공유 |
| Grok CLI | ✅ | `GROK_MODELS_BASE_URL` 라우팅 |
| Cursor | Manual setup | 프록시 URL 출력 |
| Aider | ✅ | 프록시 시작·런치 |
| Copilot CLI | ✅ | 프록시 시작·런치 |
| VS Code Copilot | ✅ | 투명 프록시, 모델 유지 |
| OpenClaw | ✅ | ContextEngine 플러그인 설치 |
| OpenCode | ✅ | 설정 주입·프록시 시작·런치 |
| Cline | ✅ | 프록시 시작·설정 주입 |
| Continue | ✅ | 프록시 시작·설정 주입 |
| Goose | ✅ | 프록시 시작·런치 |
| OpenHands | ✅ | 프록시 시작·런치 |
| Mistral Vibe | ✅ | 프록시 시작·런치 |
| Oh My Pi | ✅ | 설정 주입·프록시 시작·런치 |
| Cortex Code | Library only | 라이브러리 모드 60–65% 절감 |
| Kimi CLI | ✅ | OAuth 베어러 전달 |
| ZCode | ✅ | 프록시 시작·URL 출력 |

## 배경
AI 코딩 에이전트는 도구 호출 결과, 로그, RAG 청크 등 방대한 텍스트를 LLM에 전달해야 하며, 토큰 한도 초과와 높은 사용 비용이 실운용의 큰 장애물이다. 이를 해결하기 위해 압축을 로컬에서 수행하고 원본을 필요 시 복원하는 방식이 고안되었다.

## 왜 중요한가
개발자는 토큰 비용을 절감하면서도 응답 정확도를 유지할 수 있어 운영 비용을 크게 낮출 수 있다. 또한 프록시 기반 무코드 적용으로 기존 파이프라인을 그대로 사용하면서 지연 시간 증가 없이 컨텍스트 한도를 확장할 수 있다.
