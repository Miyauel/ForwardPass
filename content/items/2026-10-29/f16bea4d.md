---
title: '논문: 장기 작업 에이전트를 위한 다중 스케일 정책 최적화 기법'
date: '2026-10-29'
url: https://huggingface.co/papers/2610.35013
source: HF Daily Papers
summary: 장기 작업을 수행하는 LLM 에이전트의 강화학습에서 토큰 단위와 대화 턴(turn) 단위의 가치 변화를 분리해 학습시키는 다중 스케일
  정책 최적화 기법이 제안되었습니다. 연구진은 환경 피드백에 따른 크리틱 가치 변동이 주로 턴 단위에서 발생한다는 점에 착안해 학습 효율성을 대폭
  개선했습니다. 복잡한 목표를 수행하는 자율 에이전트의 훈련 안정성을 높이는 데 기여합니다.
tags:
- research
- agent
- reinforcement-learning
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2610.35013/gradient.png
---

## 핵심 내용
- Multiscale Policy Optimization (MPO) improves long-horizon agent training by aligning credit assignment and policy updates at the turn scale.
- Critic values vary primarily across assistant turns, motivating turn-level optimization with fine-grained token credit assignment.
- MPO combines Multiscale Advantage Estimation (MAE) and turn-level importance sampling.
- Experiments on search, tool-use, and automation tasks were performed with 4B and 30B-A3B models.
- A 40-token function call and a 6000-token file read in the same trajectory exhibit different variance due to turn length differences.
- The critic value is near-constant within a turn, enabling its use as a cheap per-turn anomaly score at inference.

## 주요 수치
### 모델 규모
| 구분 | 파라미터 |
|------|----------|
| 4B | 4B |
| 30B-A3B | 30B-A3B |

### 토큰 길이
| 항목 | 길이 |
|------|------|
| function call | 40-token |
| file read | 6000-token |

## 배경
장기 작업에 사용되는 LLM 에이전트는 보조 turno 단위로 환경을 상호작용하며 토큰 단위로 동작을 생성합니다. 비판 값은 주로 어시스턴트 턴 단위에서 변동한다는 관찰이 이루어졌으며, 이는 crédito 할당과 정책 업데이트를 턴 단위에 맞추기 위한 다중 스케일 최적화 기법의 동기를 제공합니다.

## 왜 중요한가
이 기법은 장시간 작업에서 토큰 단위와 턴 단위 가치 차이를 분리해 학습 효율을 크게 높이고, critic 값이 턴 내부에 일정하다는 점을 이용해 inference 시 저비용 이상 징후 탐지를 가능하게 합니다. 결과적으로 RL 훈련 비용을 절감하면서도 agente의 안정성을 확보할 수 있어, 실제 서비스에 적용하기에 유리합니다.
