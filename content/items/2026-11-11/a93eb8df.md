---
title: 엔비디아, GPU 워크로드를 초 단위로 시작·복원하는 'NVIDIA Snapshot' 오픈소스 공개
date: '2026-11-11'
url: https://developer.nvidia.com/blog/start-and-restore-gpu-workloads-in-seconds-with-nvidia-snapshot/
source: NVIDIA Developer Blog
summary: 엔비디아가 초기화된 GPU 워크로드를 빠르게 재사용할 수 있는 'NVIDIA Snapshot'을 오픈소스로 발표했습니다. 콜드 스타트
  지연을 획기적으로 줄여 대규모 추론 서비스나 에이전트가 필요할 때 즉시 모델 인스턴스를 복원하여 서비스 응답 속도를 높일 수 있습니다.
tags:
- infra
- tooling
- nvidia
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://developer-blogs.nvidia.com/wp-content/uploads/2026/11/nvidia-snapshot-gpu-checkpoint-restore-660x370.jpg
---

## 핵심 내용
- NVIDIA가 오픈소스로 공개한 'NVIDIA Snapshot'은 초기화된 GPU 워크로드를 재사용 가능하게 하여 인ферен스 복원을 초 단위로 가능하게 함
- 대규모 추론 서비스나 에이전트에서 콜드 스타트 지연을 획기적으로 줄여 서비스 응답 속도를 높일 수 있음
- vLLM, SGLang, TensorRT LLM 등 다양한 인ферен스 엔진과 통합 가능하며, 8GPU 이상의 대규모 MoE 모델도 지원

## 주요 수치
| 모델 | 엔진 | 병렬성 | 체크포인트 시간 (s) | 콜드 스타트 (s) | Snapshot 복원 (s) | 속도 향상 |
|------|------|--------|-------------------|-----------------|------------------|----------|
| Qwen3-0.6B | vLLM | TP1 | 15.30 | 104.43 | 4.66 | 22.40x |
| Qwen3-14B | vLLM | TP1 | 19.98 | 122.76 | 5.72 | 21.45x |
| DeepSeek-V4.1-Flash | vLLM | TEP8 | 274.75 | 1110.65 | 30.96 | 35.87x |
| GLM-5.3-NVFP4 | vLLM | TEP8 | 282.80 | 393.65 | 28.64 | 13.74x |

## 배경
NVIDIA는 원래 NVIDIA Dynamo 인ферен스 워커용으로 개발된 Snapshot을 오픈소스로 공개했으며, 현재는 vLLM, SGLang, TensorRT LLM 등 다양한 인프라와 통합할 수 있도록 설계됨

## 왜 중요한가
대규모 추론 서비스나 에이전트 운영에서 콜드 스타트 지연은 서비스 확장성과 응답 속도에 직접적인 영향을 미치므로, Snapshot의 초단위 복원 기능은 매우 중요함. 특히 8GPU 이상의 MoE 모델에서도 45초 이내로 복원 가능하여 실시간 서비스 유지에 기여함
