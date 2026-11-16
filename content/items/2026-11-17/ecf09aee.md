---
title: 엔비디아 베라 루빈 NVL72, MLPerf 엔드포인트에서 에이전트 추론 성능 주도
date: '2026-11-17'
url: https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-leads-agentic-inference-performance-on-mlperf-endpoints-v1-0/
source: NVIDIA Developer Blog
summary: 엔비디아의 차세대 시스템이 복잡한 대화 기록과 툴 호출이 동반되는 에이전틱 추론 워크로드 벤치마크에서 뛰어난 성능을 입증했습니다.
tags:
- hardware
- inference
- agent
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://developer-blogs.nvidia.com/wp-content/uploads/2026/11/mlperf-endpoints-vera-rubin-featured-660x370.png
---

## 핵심 내용
- NVIDIA Vera Rubin NVL72는 MLPerf Endpoints v1.0에서 NVIDIA GB300 NVL72 대비 전력당 처리량(throughput per kW)이 10배 이상 높아 에이전트 추론 워크로드에서 주도적인 성능을 보였다.
- 베라 루빈 NVL72(32 가속기) 결과: 동시성 1,024쿼리, TTFT P90 4,673.9 ms, 시스템 TPS 41,414.2 tokens/sec, E2E 평균 인터랙티비티 50.4 tokens/sec per user, 동작 전력 100.89 kW. GB300 NVL72(48 가속기) 결과: 동시성 48쿼리, TTFT P90 2,305.1 ms, 시스템 TPS 2,210.4 tokens/sec, E2E 평균 인터랙티비티 56.2 tokens/sec per user, 동작 전력 60 kW.
- Table 1에 따르면 Kimi K3 모델은 전력당 처리량 비율 10×, E2E 인터랙티비티 비율 3×; DeepSeek‑V4.1‑Flash는 각각 9×·5×; Qwen3.6‑35B‑A3B는 5×·3×를 기록했다.
- Vera Rubin GPU는 HBM4 메모리, Tensor Core, 6세대 NVLink를 결합해 대규모 대화 히스토리와 툴 호출을 빠르게 처리한다.
- 컨텍스트 재사용, 프리픽스 캐싱, 프리필·디코드 분리 서빙, 모델‑특화 커널, 추측적 토큰 생성 등 소프트웨어 최적화가 하드웨어와 결합돼 에이전트 추론 효율을 크게 끌어올렸다.

## 주요 수치
**전력당 처리량·인터랙티비티 비율 (Table 1)**
| 모델 | 전력당 처리량 비율 | E2E 인터랙티비티 비율 |
|---|---|---|
| Kimi K3 | 10x | 3x |
| DeepSeek‑V4.1‑Flash | 9x | 5x |
| Qwen3.6‑35B‑A3B | 5x | 3x |

**벤치마크 상세 (Vera Rubin vs GB300)**
| 플랫폼 | 가속기 수 | 동시성 (쿼리) | TTFT P90 (ms) | 시스템 TPS (tokens/sec) | E2E 평균 인터랙티비티 (tokens/sec per user) | 동작 전력 (kW) |
|---|---|---|---|---|---|---|
| NVIDIA Vera Rubin NVL72 | 32 | 1,024 | 4,673.9 | 41,414.2 | 50.4 | 100.89 |
| NVIDIA GB300 NVL72 | 48 | 48 | 2,305.1 | 2,210.4 | 56.2 | 60 |

## 배경
에이전트형 AI 워크로드는 다중 턴 대화 기록과 툴 호출을 반복하면서 높은 응답성을 요구한다. MLPerf Endpoints v1.0은 이러한 워크로드를 코딩·엔터프라이즈 시나리오를 통해 평가해, 처리량과 응답성 사이의 균형을 측정한다.

## 왜 중요한가
전력당 10배 이상의 처리량 향상은 데이터센터 운영 비용을 크게 낮추고, 동일 전력 예산 내에서 더 많은 에이전트를 동시에 서비스할 수 있게 한다. 또한, 컨텍스트 재사용·프리필·디코드 분리와 같은 최적화는 지연 시간을 감소시켜 실시간 의사결정이 필요한 비즈니스 애플리케이션의 신뢰성을 높인다.
