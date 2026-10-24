---
title: Sebastian Raschka, '추론 모델 직접 구축하기' 11시간 실무 강의 공개
date: '2026-10-25'
url: https://magazine.sebastianraschka.com/p/building-reasoning-models
source: Ahead of AI
summary: 머신러닝 연구자 Sebastian Raschka가 Python과 PyTorch를 이용해 추론 특화 LLM을 직접 구현하는 11시간
  분량의 무료 비디오 코스를 공개했습니다. 테스트 타임 스케일링, 강화학습(RL), 지식 증류, 모델 평가 기법 등 최신 추론 모델의 핵심 원리를
  코드로 다룹니다. 추론 모델 파이프라인을 직접 구축하려는 엔지니어에게 유용한 엔지니어링 가이드입니다.
tags:
- research
- tutorial
- llm
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://substackcdn.com/image/fetch/$s_!1SoS!,w_1200,h_675,c_fill,f_jpg,q_auto:good,fl_progressive:steep,g_auto/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F519db120-1320-411b-adec-a88865345f2c_4083x2916.jpeg
---

## 핵심 내용
- Sebastian Raschka는 Python과 PyTorch를 활용해 추론 특화 LLM을 직접 구현하는 11시간 분량의 무료 비디오 코스를 공개했습니다.
- 코스는 사전 학습된 Qwen3 0.6B 모델을 기반으로 하며, 텍스트 생성, KV 캐싱, 추론‑시간 스케일링, 강화학습(RLVR), 지식 증류 등 8개의 강의로 구성됩니다.
- 주요 실습에는 MATH-500 평가 데이터셋을 이용한 수학 답안 검증기 구축과 이를 보상 신호로 활용한 GRPO 기반 강화학습이 포함됩니다.
- 강의는 CPU에서도 초기 실습이 가능하고, 후반 실험·학습 단계에서는 GPU 사용을 권장합니다.
- 추가로 90분 분량의 AI Reasoning Models 개념 강의가 LinkedIn Learning에 제공됩니다.

## 주요 수치
**코스 및 자료 요약**
| 항목 | 내용 |
|---|---|
| 강의 총 시간 | 11시간 |
| 영상 수 | 8 |
| 사용 모델 | Qwen3 0.6B |
| 평가 데이터셋 | MATH-500 |
| 추가 개념 강의 시간 | 90분 |

## 배경
최근 LLM이 추론 모델 형태로 진화하면서, 대부분의 최신 LLM은 가변적인 추론 노력 설정을 제공하고 있습니다. Raschka는 이러한 추론 모델의 핵심 원리를 코드 수준에서 직접 구현해 이해를 돕고자 합니다.

## 왜 중요한가
실무 개발자는 사전 학습된 모델을 바로 활용하면서도 추론‑시간 스케일링·강화학습·증류와 같은 고급 기법을 적용해 성능을 최적화할 수 있습니다. 본 코스는 Python·PyTorch 환경에서 단계별 구현 예제를 제공하므로, 엔지니어가 자체 추론 파이프라인을 구축하고 평가·튜닝하는 데 실질적인 가이드를 제공합니다.
