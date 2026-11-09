---
title: 메타, 초경량·고효율 에이전트 전용 추론 모델 'Muse Ember' 공개
date: '2026-11-10'
url: https://research.meta.ai/blog/muse-ember
source: Hacker News
summary: 메타가 복잡한 추론, 반복적 도구 호출, 라우팅 등 에이전트 워크플로 실행에 특화된 경량 모델 Muse Ember를 발표했습니다.
  100만 토큰 컨텍스트와 51만 토큰 출력을 지원하며, 100만 입력 토큰당 10센트 수준의 저렴한 비용으로 상위 모델급 성능을 제공합니다.
tags:
- llm
- agent
- open-source
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://research.meta.ai/articles/muse-glint/hero/blog-header-light-v1.webp
---

## 핵심 내용
- 메타는 복잡한 추론과 에이전트 워크플로 실행에 특화된 초경량·고효율 모델 'Muse Ember'를 공개했다.
- 100만 토큰 컨텍스트 윈도우와 최대 51만 토큰 출력을 지원하며, Meta Model API를 통해 `muse-ember-1.0`으로 이용할 수 있다.
- 가격은 100만 입력 토큰당 $0.10, 캐시된 입력 토큰 100만 개당 $0.004, 100만 출력 토큰당 $0.50로 책정되었다.
- 텍스트, 이미지, 오디오, 비디오를 네이티브로 이해하며, 반복적인 코딩 서브태스크와 도구 호출, 라우팅 작업에서 높은 효율을 발휘한다.
- 출시 전 메타 슈퍼인텔리전스 스케일링 프레임워크를 통해 안전성 평가를 거쳤으며 고위험 임계값 아래를 유지했다.

## 주요 수치

**가격 및 토큰 사양**
| 구분 | 사양 및 가격 |
|---|---|
| 컨텍스트 윈도우 | 1M-token |
| 최대 출력 토큰 | 512K |
| 입력 토큰 비용 | $0.10 per million |
| 캐시된 입력 토큰 비용 | $0.004 per million |
| 출력 토큰 비용 | $0.50 per million |

**평가 결과 (Max Reasoning)**
| 벤치마크 | Muse Ember (max) | Claude Haiku 5.5 (max) | GPT-6 Luna (max) |
|---|---|---|---|
| AutomationBench-AAE2E | 37.8% | 13.9% | 20.2% |
| Agents' Last Exam | 61.6% | 57.0% | 57.1% |
| Personal Superintelligence Index | 46.8% | 36.1% | 37.0% |
| Terminal-Bench 4.0 | 40.9% | 39.2% | 16.4% |
| Coding Agent Index-AA | 46 | 37 | 31 |
| FrontierCode 2.0-AA | 27.2% | 34.9% | 25.2% |
| GDP.pdf-AA | 22.8% | 20.8% | 22.8% |
| OSWorld 2.1 (partial) | 69.5% | 68.9% | 50.5% |
| PerceptionBench (w/ tools) | 80.6% | 78.6% | 62.8% |

**Muse Ember와 Muse Spark 1.3 비교**
| 지표 | Muse Ember (max) | Muse Spark 1.3 (max) |
|---|---|---|
| Intelligence Index | 36 | 37 |
| Cost Per Intelligence Index Task | $0.14 | $2.39 |
| Price Per 1M Input / Output Tokens | $0.10(input)$0.50(output) | $1.25(input)$4.25(output) |

## 배경
메타는 복잡한 문제 해결을 위한 Muse Wonder와 에이전트 워크플로를 지원하는 Muse Spark에 이어, 반복적이고 대규모의 에이전트 및 코딩 작업을 처리할 수 있는 모델을 개발했다. Muse Ember는 Muse Wonder Full을 활용해 최초로 훈련된 모델로 평가된다.

## 왜 중요한가
실무 개발자 입장에서 저렴한 비용($0.14 수준의 작업 비용)으로 상위 모델 수준의 에이전트 및 코딩 성능을 대규모 제품에 적용할 수 있다. 긴 컨텍스트와 멀티모달 기능을 통해 복잡한 비즈니스 워크플로 자동화와 긴 문서 파싱을 효율적으로 구현할 수 있다.
