---
title: 10년 된 Inception CNN, 피부암 진단 평가서 최신 거대 LLM 능가
date: '2026-10-26'
url: https://news.hada.io/topic?id=35987
source: GeekNews
summary: 200개 피부 병변을 진단하는 테스트에서 20분간 파인튜닝된 Inception v3 기반 CNN이 62%의 정확도를 기록하며 최신
  대형 멀티모달 LLM(42%)들을 크게 앞섰습니다. 파운데이션 모델의 범용 추론 능력과 별개로 정밀한 전문 의료 분류 태스크에서는 정제된 소형
  특화 모델이 여전히 우위에 있음을 시사합니다. 도메인 특화 문제를 해결할 때 무조건 거대 LLM을 선택하기보다 맞춤형 경량 모델이 더 효율적일
  수 있음을 실증했습니다.
tags:
- research
- cv
- llm
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://social.news.hada.io/topic/35987?v=28f3b344c1c9d7a97c36fa7b7df6943d
---

## 핵심 내용
- Inception v3 기반 CNN은 200개 피부 병변 중 125개(62%)를 정확하게 진단하며, 20분간 H100 GPU 한 대에서 미세 조정되었습니다.
- GPT-6 Astra와 Claude Fable 5.1는 각각 84개(42%)와 85개(42%)로 정확도가 낮았습니다.
- CNN은 흑색종 30개 중 18개를 진료 종료 대상으로 판단했고, GPT-6 Astra는 3개, Claude Fable 5.1은 4개였습니다.
- LLM은 기저세포암·광선각화증 사례에서 과도하게 진단을 선택했으며, CNN은 놓친 흑색종을 양성 병변으로 오인하는 오류가 있었습니다.
- 표본 규모가 작아(200건, 흑색종 30개) 결과의 일반화 한계가 있습니다.

## 주요 수치
| 모델 | 정확도(%) | 첫 번째 진단 맞춤 흑색종 수 | 진료 종료 melanoma 판단 수 |
|------|-----------|--------------------------|--------------------------|
| Inception v3 CNN | 62 | 13 | 18 |
| GPT-6 Astra | 42 | 8 | 3 |
| Claude Fable 5.1 | 42 | 11 | 4 |

## 배경
이 연구는 조직병리로 확인된 200건의 피부 병변을 6가지 진단으로 분류하는 시험을 진행했으며, Inception v3 기반 CNN을 20분간 H100 GPU 한 대에서 미세 조정 후 평가했습니다. 최신 대형 멀티모달 LLM인 GPT-6 Astra와 Claude Fable 5.1와 비교했으며, 결과는 소형 특화 모델이 정밀 의료 분류 과제에서 여전히 우수함을 보여주었습니다.

## 왜 중요한가
실무 개발자는 대형 LLM보다 작은 맞춤형 모델을 사용해 정확도와 연산 효율을 동시에 확보할 수 있어, 비용 효율적인 진료 지원 시스템 구현에 유리합니다.
