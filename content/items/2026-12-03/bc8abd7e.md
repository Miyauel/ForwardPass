---
title: 구글 딥마인드, Gemma 4 기반 세포 반응 예측 오픈 AI 모델 'Cellgemma' 공개
date: '2026-12-03'
url: https://the-decoder.com/google-deepminds-new-ai-maps-active-human-genes-to-predict-how-drugs-and-immune-signals-alter-cell-behavior/
source: The Decoder
summary: 구글 딥마인드가 실제 실험 없이 신약과 면역 신호가 인간 세포 행동에 미치는 영향을 예측할 수 있도록 설계된 오픈 AI 모델 'Cellgemma'를
  공개했습니다. 이 모델은 Gemma 4를 기반으로 방대한 데이터셋을 학습해 구축되었습니다.
tags:
- google deepmind
- biology
- open model
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://the-decoder.com/wp-content/uploads/2026/12/deepmind_cellgemma.png
---

## 핵심 내용
- 구글 딥마인드가 실제 실험 없이 인간 세포 행동에 미치는 신약 및 면역 신호의 영향을 예측하는 오픈 AI 모델 'Cellgemma'를 공개했다.
- Cellgemma는 약 20,000개의 인간 유전자 각각에 고유 토큰을 할당하며, 약물, 면역 신호, CRISPR 유전자 편집 등에 따른 세포 반응을 계산한다.
- Gemma 4 E4B를 기반으로 구축되었으며, 이전 27B 모델 크기의 6분의 1 수준이고 5억 6,400만 개 이상의 세포 상태 데이터셋으로 학습되어 단일 GPU에서 실행된다.
- 100만 건 이상의 시뮬레이션을 통해 갑상선암 세포에서 표면 단백질 GPNMB를 증가시키는 약물을 찾아내어, 내성을 가진 종양 세포를 CAR-T 세포가 사멸시키도록 도왔다.
- 허깅페이스, 구글 코랩, 구글 AI 스튜디오에서 Apache 2.0 오픈 라이선스로 이용할 수 있다.

## 주요 수치

**Cellgemma 모델 사양 및 성능**

| 항목 | 수치 |
| :--- | :--- |
| 기반 모델 | Gemma 4 E4B |
| 크기 비교 | 이전 27B 세포 분석 모델의 6분의 1 |
| 학습 데이터 | 5억 6,400만 개 이상의 세포 상태 (564 million cell states) |
| 대상 유전자 수 | 약 20,000개의 인간 유전자 |
| 시뮬레이션 횟수 | 100만 건 이상 |
| 하드웨어 요구사항 | 단일 GPU |

## 배경
구글 딥마인드의 연구원인 Shekoofeh Azizi와 Joelle Barral에 따르면, 수천 가지 화합물에 대한 가상 사전 테스트는 연구원들이 실험실 실험을 더 정확하게 계획하는 데 도움을 준다. 이 시스템은 화학 약물, 사이토카인, CRISPR 유전자 편집뿐만 아니라 환자 종양 데이터를 활용한 실제 치료 반응까지 계산한다.

## 왜 중요한가
실제 실험 없이 컴퓨터로 신약과 면역 신호가 세포 행동에 미치는 영향을 정확하게 예측할 수 있게 됨으로써, 연구원들이 실험실 실험을 더욱 정밀하게 계획하고 새로운 치료법을 발굴하는 과정을 크게 가속화할 수 있다.
