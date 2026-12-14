---
title: 의료 전문 지능 강화 위한 오픈웨이트 MoE 모델 'LingSante-3.1-flash' 공개
date: '2026-12-15'
url: https://huggingface.co/papers/2612.16318
source: HF Daily Papers
summary: 총 560B 파라미터와 토큰당 25B 활성화 구조를 가진 의료 특화 오픈웨이트 MoE 모델 'LingSante-3.1-flash'가
  허깅페이스 데일리 페이퍼에 소개되었습니다.
tags:
- medical ai
- open weight
- moe
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/openrouter/openrouter/free
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2612.16318/gradient.png
---

## 핵심 내용
- LingSante-3.1-flash는 의료 추론과 전문적 판단을 강화하면서 일반 능력도 유지하도록 설계된 오픈웨이트 mixture-of-experts 모델로, 총 560B 파라미터와 토큰당 25B 활성화 파라미터 구조를 갖는다.
- 진화하는 근거를 해석하고 무엇을 조회할지 결정하며 환경에서 행동해 결과를 전달해야 하는 헬스케어 워크플로를 목표로 한다.
- 학습은 2.4T-token 의료 코퍼스를 포함한 혼합 코퍼스 사전학습, 진단 경로·사례 보고서·tool-use trajectories로 임상 근거와 진단 추론, 에이전트 상호작용을 연결하는 midtraining, 의료 추론·행동 정렬·장기 상호작용을 검증 가능한 과제로 바꾸는 post-training의 다단계 파이프라인으로 구성된다.
- 이를 통해 고립된 능력이 아닌 근거에 기반한 판단과 상태 의존적 행동을 학습하도록 했다.
- 특화된 강화학습 능력은 multi-teacher on-policy distillation (MOPD)으로 단일 모델에 통합됐고, 과제 간 불균형과 교사 감독 충돌을 다뤘으며 교사 선호와 다른 학생의 유효한 해법을 보존하는 exploratory MOPD (E-MOPD)가 도입됐다.
- 광범위한 평가에서 의료와 일반 도메인의 복잡한 추론 및 agentic tasks에서 강한 성능을 보였으며, 가중치는 https://huggingface.co/inclusionAI/LingSante-3.1-flash 에 공개됐다.

## 주요 수치
| 항목 | 수치 |
| --- | --- |
| 총 파라미터 | 560B |
| 토큰당 활성화 파라미터 | 25B |
| 의료 코퍼스 규모 | 2.4T-token |

## 배경
원문은 헬스케어 워크플로에서 모델이 변화하는 근거를 해석하고 조회 대상을 결정하며 환경에서 행동해야 한다고 설명한다. 이에 따라 지식 습득에서 임상 의사결정 실행으로 단계적으로 이동하는 학습이 필요하다고 제시한다.

## 왜 중요한가
의료 추론과 일반 능력을 함께 유지하면서 근거 기반 판단과 상태 의존적 행동을 하나의 오픈웨이트 모델에 통합했다는 점이 핵심이다. 복잡한 추론과 agentic tasks에서의 강한 성능은 의료 도메인 특화 모델이 판단과 실행을 함께 다루려는 방향을 보여준다.
