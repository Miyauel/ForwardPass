---
title: 'Jeveration: 고품질 이미지 생성으로 확장된 시스템 원 모델 패러다임'
date: '2026-11-20'
url: https://huggingface.co/papers/2611.24738
source: HF Daily Papers
summary: 빠르고 병렬적인 예측으로 결정을 내리는 시스템 원 모델의 패러다임을 적용하여 높은 품질의 이미지를 생성하는 'Jeveration'
  논문이 소개되었습니다.
tags:
- hf papers
- image generation
- system one
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2611.24738/gradient.png
---

## 핵심 내용
- Jeveration은 고정된 Vision-Language 모델을 재활용해 단일 순전파만으로 512×512 해상도의 이미지를 생성한다.
- 동일한 모델 체크포인트가 텍스트‑투‑이미지, 이미지‑투‑이미지, 그리고 밀집 예측(dense prediction) 세 작업을 모두 수행한다.
- 모든 위치를 공유 랜덤 상태에 조건화해 병렬 예측이 일관된 이미지를 만들도록 설계했으며, 이를 위해 이산 이미지 코드 분포를 사전 학습한다.
- 512×512 이미지를 78 ms에 생성해 기존 통합 모델보다 최대 122배 빠른 속도를 보인다.
- Jeveration의 구현·데모·코드는 공개되어 있으며, 프로젝트 페이지와 Hugging Face 스페이스에서 체험할 수 있다.

## 주요 수치
**성능 지표**
| 항목 | 값 |
|------|----|
| 이미지 해상도 | 512×512 |
| 생성 시간 | 78 ms |
| 기존 모델 대비 속도 향상 | 122× |

## 배경
System One 모델은 빠르고 병렬적인 예측을 통해 즉시 결정을 내리는 패러다임을 제공한다. 기존 연구에서는 이 패러다임을 텍스트‑투‑이미지와 같은 단일 작업에만 적용했으나, Jeveration은 이를 확장해 하나의 모델이 여러 비전 작업을 동시에 수행하도록 설계했다.

## 왜 중요한가
실무 개발자는 이미지 생성·변환·밀집 예측을 별도 모델로 관리할 필요가 없어 인프라 비용과 복잡성을 크게 줄일 수 있다. 78 ms라는 초고속 응답은 실시간 인터랙티브 서비스나 모바일 환경에서도 높은 사용자 경험을 제공한다.
