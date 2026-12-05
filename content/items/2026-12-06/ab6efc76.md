---
title: 애플, 멀티모달 이해와 생성을 동시 학습하는 통합 표현 모델 'CoRe' 발표
date: '2026-12-06'
url: https://machinelearning.apple.com/research/core-contextual-representations
source: Apple Machine Learning Research
summary: 애플 머신러닝 연구팀은 이해(Understanding)와 생성(Generation) 작업을 단일 문맥 표현으로 공동 학습하는 CoRe
  모델을 공개했다. 이미지와 텍스트 표현이 서로를 조건화하며 스크래치부터 학습되어 별도 모델 없이도 이해와 생성을 효과적으로 연결한다.
tags:
- apple
- multimodal
- deep learning
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://mlr.cdn-apple.com/media/Home_1200x630_48225d82e9.png
---

## 핵심 내용
- 애플 머신러닝 연구팀이 이미지와 텍스트의 이해(Understanding) 및 생성(Generation) 작업을 단일 문맥 표현으로 공동 학습하는 통합 표현 모델 'CoRe'를 발표했다.
- CoRe는 3억 8,300만(383M) 개의 파라미터로 CC12M 데이터셋을 통해 스크래치부터 학습되었으며, 추론 시 사전 학습된 언어 모델, 텍스트 인코더, VAE를 사용하지 않는다.
- CC12M 데이터로 학습된 CoRe는 전역 이해(global understanding) 측면에서 동일한 데이터를 사용한 대조 학습 전용(contrastive-only) 베이스라인과 성능이 일치한다.
- 이미지 생성 평가인 COCO-30K FID에서 10.10을 기록하여 사전 학습된 구성 요소를 기반으로 한 훨씬 더 큰 생성기들과 견줄 만한 성능을 보였다.
- 이해 작업은 표현을 의미론적으로 조직하고, 생성 작업은 더 많은 정보를 유지하도록 만들어 하나의 단일 표현만으로도 충분히 작동한다.

## 주요 수치

**CoRe 모델 성능 및 사양**

| 지표/사양 | 수치 |
| --- | --- |
| 파라미터 수 | 383M |
| 학습 데이터셋 | CC12M |
| COCO-30K FID | 10.10 |

## 배경
기존의 통합 멀티모달 모델들은 이산 토큰화로 인해 시각적 충실도가 떨어지거나, 인과적 텍스트 생성과 확산 기반 디노이징을 결합하는 등의 구조적 비대칭성을 지니고 있었다. 또한 비전-언어 모델을 생성용으로 적응시킬 때 사전 학습된 이해 능력이 저하되는 한계가 있었다.

## 왜 중요한가
별도의 사전 학습 모델 없이도 이해와 생성을 하나의 공간에서 동시에 최적화할 수 있음을 입증하여, 멀티모달 AI 모델의 구조를 단순화하고 효율성을 높이는 새로운 방향을 제시한다.
