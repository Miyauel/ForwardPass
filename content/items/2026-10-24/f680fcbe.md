---
title: 'IQuest-Q1: CLI 자율 에이전트 전용 320B MoE 파운데이션 모델'
date: '2026-10-24'
url: https://huggingface.co/papers/2610.30949
source: HF Daily Papers
summary: 터미널 CLI 환경 제어에 특화된 320B 규모(활성 파라미터 15B)의 희소 MoE 파운데이션 모델 IQuest-Q1이 공개되었습니다.
  3단계 학습 파이프라인을 거쳐 셸 환경 탐색, 명령 실행, 에러 복구 등 에이전트 동작 전반의 성능을 크게 강화했습니다.
tags:
- agent
- llm
- research
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2610.30949/gradient.png
---

## 핵심 내용
- IQuest-Q1은 터미널 CLI 환경 제어에 특화된 희소 Mixture-of-Experts(MoE) 파운데이션 모델이다.
- 총 320B 파라미터 규모이며, 이 중 활성 파라미터는 15B이다.
- 3단계 학습 파이프라인(사전 학습, 미드 트레이닝, 포스트 트레이닝)을 거쳐 에이전트 코딩 및 일반 역량을 강화했다.
- 사전 학습 단계에서는 Stable SplitNorm, Muon, muP 등을 결합하여 안정적이고 효율적인 학습을 진행했다.
- 미드 트레이닝에서는 도메인과 형식을 확장하고 컨텍스트를 점진적으로 늘렸으며, 포스트 트레이닝에서는 SFT, 도메인 특화 RL, MOPD 등을 결합했다.
- 커뮤니티 연구와 개발을 지원하기 위해 오픈소스로 공개되었다.

## 왜 중요한가
실무 개발자 관점에서 터미널 CLI 환경과 셸 제어에 특화된 고성능 MoE 모델이 오픈소스로 공개됨에 따라, 자율 에이전트 기반의 코딩 및 시스템 자동화 워크플로우를 구축하는 데 유용한 기반 도구가 될 수 있다. 특히 320B 규모의 대형 모델이면서도 15B의 활성 파라미터만을 사용하여 효율성과 성능을 동시에 추구한 점이 주목할 만하다.
