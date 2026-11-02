---
title: Colibri, 디스크 스트리밍 기반 프런티어 MoE 구동용 순수 C 엔진
date: '2026-11-03'
url: https://github.com/JustVugg/colibri
source: GitHub Trending
summary: 외부 의존성 없이 순수 C로 개발된 경량 추론 엔진 Colibri가 공개되어 개인용 하드웨어에서도 프런티어급 MoE 모델 구동을 지원합니다.
  전체 가중치를 VRAM에 올리는 대신 활성화된 전문가 가중치만 디스크에서 실시간 스트리밍해 하드웨어 제약을 해소했습니다.
tags:
- open-source
- llm
- tooling
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/6ecffe1f77e52240c6a924dcf66e29e2e4318cd48ba8b1ced162c7999e3c6f65/JustVugg/colibri
---

## 핵심 내용
- Colibri는 외부 의존성 없이 순수 C로 개발된 경량 추론 엔진으로, 개인용 하드웨어에서 프런티어급 Mixture-of-Experts(MoE) 모델 구동을 지원한다.
- 전체 모델 가중치를 VRAM에 올리는 대신, 밀집 레이어(어텐션, 공유 전문가, 임베딩)는 RAM에 두고 활성화된 전문가 가중치만 디스크에서 실시간 스트리밍한다.
- GPU는 선택 사항이며, NVIDIA 카드의 경우 CUDA를, 그 외에는 Vulkan을 통해 GPU 가속을 지원한다.
- 최소 8GB의 RAM(16GB 이상 권장)과 최소 모델 기준 22GB의 여유 디스크 공간이 필요하다.
- 대화형 챗봇, 웹 대시보드, OpenAI 및 Anthropic 호환 API 서버 기능을 제공한다.

## 주요 수치

**소형 모델 (RAM 구동)**
| 모델 | `--model` | 다운로드 | RAM | GPU | 측정 성능 |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | `qwen36-35b` | 23 GB | 10 / 20 GB | CUDA, Vulkan (통합 그래픽 지원) | CPU 6.0 tok/s, 통합 그래픽 Vulkan 9.9 tok/s (A); CUDA 30.0 tok/s (C) |
| Qwen3-Coder-30B-A3B | `qwen3-coder-30b` | 19 GB | 8 / 18 GB | CUDA, Vulkan (통합 그래픽 지원) | 모든 전문가 RAM 상주 시 8.5-9.6 tok/s, 레이어당 32개 시 5.1 tok/s (A, CPU) |
| Qwen-Image-2.1 | `qwen-image-2.1` | 33 GB | 12 / 18 GB | Vulkan | 768x512 이미지 1장 생성에 2분 40초 (8 Zen 4 코어, CPU) |

**대형 모델 (디스크 전문가 스트리밍)**
| 모델 | `--model` | 다운로드 | RAM | GPU | 측정 성능 |
|---|---|---|---|---|---|
| DeepSeek V4 Flash REAP 150B | `deepseek-v4-flash-reap` | 85 GB | 16 / 32 GB | CUDA, Vulkan | |
| DeepSeek V4 Flash (284B) | `deepseek-v4-flash` | 167 GB | 16 / 32 GB | CUDA, Vulkan | 32GB RAM(Ryzen 7 5800X)에서 0.93 tok/s, 63GB RAM(Ryzen 9 5950X)에서 1.24 tok/s (CPU 전용); CUDA(RTX 5080, 32GB, NVMe 2개)에서 1.5-1.6 tok/s |
| MiMo-V2.6 Flash (309B) | `mimo-v2.6-flash` | 172 GB | 32 / 52 GB | Vulkan | 2.34-3.37 tok/s (A, CPU) |
| Qwen3.8-Flash-Next (125B + 51B n-gram) | `qwen38-flash-next` | 186 GB | 24 / 32 GB | CUDA, Vulkan (통합 그래픽 지원) | 레이어당 32-96 전문가 시 1.91-2.56 tok/s; 선택적 int4 전문가 시 3.99 tok/s (A, CPU) |
| GLM-5.2 (744B) | `glm-5.2` | 429 GB | 16 / 24 GB | CUDA, Vulkan | 25GB 노트북 콜드 0.05-0.1 tok/s; 128GB Ryzen AI Max+ 395에서 1.83; 6x RTX 5090에서 9.0-9.2 |
| GLM-5.3 (744B) | `glm-5.3` | 419 GB | 16 / 24 GB | CUDA, Vulkan | |
| Inkling (975B) | `inkling` | 514 GB | 다운로드 시 120 / 128 GB; dense 변환 후 25 GB | CUDA, Vulkan | 0.25 tok/s (Ryzen 9 7900, 187 GB, RTX A6000) |
| MiMo-V2.6 Pro (1.02T) | `mimo-v2.6-pro` | 564 GB | 54 / 64 GB | Vulkan | 0.66-0.79 tok/s (A, CPU) |
| Kimi K3 (2.8T) | `kimi-k3` | 1.56 TB | 32 / 64 GB | CUDA, Vulkan | 토큰당 약 9.4초, 전문가 읽기 속도 6.3 GB/s |

**수동 변환/준비 단계 필요 모델**
| 모델 | 다운로드 및 디스크 크기 | RAM | GPU | 측정 성능 |
|---|---|---|---|---|
| OLMoE (7B) | 14 GB, int8 변환 후 7 GB | 8 GB | Vulkan | 22-23 tok/s (A, CPU) |
| Qwen3.8-27B (dense) | 56 GB, 변환 후 51 GB | int4 시 20 GB, int8 시 30 GB | Vulkan | int4 시 3.45 tok/s, int8 시 2.1 tok/s (16스레드 CPU 서버) |
| GLM-5.3-Flash (321B) | 328 GB, 195 GB로 샤드별 변환 | 25 GB | CUDA, Vulkan | 웜 토큰당 약 20초, 콜드 44초 (6코어, 25 GB, 일반 디스크) |
| DeepSeek V4.1 Flash (552B) | 510 GB | 약 18 GB + 전문가 캐시 (레이어당 8개 시 피크 24.8 GB) | Vulkan | 0.21-0.24 tok/s (16스레드 CPU 서버, 68% 적재) |

## 배경
수백억에서 수조 개의 파라미터를 가진 혼합 전문가(MoE) 모델은 각 토큰을 처리할 때 전체 가중치의 아주 일부분만 사용한다. Colibri는 이 특성을 활용하여 전체 모델을 고속 메모리에 올리는 대신 필요한 부분만 디스크에서 실시간으로 읽어오는 방식을 채택했다.

## 왜 중요한가
실무 개발자는 고가의 서버급 하드웨어가 없어도 개인용 컴퓨터에서 수백억~수조 파라미터 규모의 프런티어급 AI 모델을 구동할 수 있게 된다. 추가적인 외부 의존성이나 복잡한 설정 없이 순수 C 기반으로 작동하여 개발과 테스트가 용이하다.
