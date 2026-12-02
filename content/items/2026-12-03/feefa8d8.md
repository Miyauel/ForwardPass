---
title: 미스트랄 AI, 왜곡 없는 워터마크 기술 'Keyrings' 및 'TextOrca' 공개
date: '2026-12-03'
url: https://mistral.ai/news/keyrings-textorca-watermark/
source: Mistral AI
summary: 미스트랄 AI가 다양성을 보존하고 왜곡이 없는 워터마크 기술과 탐지기를 추측 디코딩 방식으로 새롭게 선보였다.
tags:
- mistral ai
- watermark
- textorca
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://mistral.ai/cms-media/api/media/file/cover-mistral-sovereign%20copie.webp
---

## 핵심 내용
- 미스트랄 AI는 다양성을 보존하고 왜곡이 없는 대형언어모델(LLM) 워터마크 기술인 'Keyrings'와 탐지기 'TextOrca'를 공개했다.
- Keyrings는 Gumbel-max 샘플링과 비밀 PRF 키를 사용하여 모델의 다음 토큰 확률 분포를 왜곡하지 않으면서 텍스트에 워터마크를 삽입한다.
- $L$개의 키 뱅크(keyring)와 $m$개의 콘텐츠 키를 활용하여 반복 프롬프트 간의 다양성을 회복하며, 선택적으로 가우스 콥ULA(Gaussian-copula) 혼합을 지원한다.
- 탐지기인 TextOrca는 확률 기반 가중치를 통해 정확하고 보수적인 p-값을 제공하며, 보정이 필요 없이 기존 탐지기들(TextSeal 등 포함)보다 뛰어난 탐지력을 발휘한다.
- 추측 디코딩(speculative decoding)을 지원하며 출력 품질을 유지하고, 기계 검증된 Lean 4 + Mathlib 증명으로 안전성이 확인되었다.

## 주요 수치
**탐지율 및 성능**
| 조건 / 모델 | 탐지율 (FPR 0.1%) |
| --- | --- |
| 256토큰 ML4 출력 (Keyrings 및 Keyrings + Copula) | 91% – 95% |
| Qwen3.6-27B 및 Qwen3.5-9B | 기존 SynthID-Text, textGrain, TextSeal-2 대비 우수한 탐지력 유지 |

## 배경
기존의 워터마크 기술은 어휘를 분할하고 녹색 토큰의 로짓을 상향 조정하는 방식을 사용하여 모델의 생성 확률을 왜곡하거나 반복 프롬프트에서 다양성을 떨어뜨리는 문제가 있었다. 미스트랄 AI는 모델의 원래 분포를 왜곡하지 않으면서도 보안성과 다양성을 모두 충족하는 새로운 워터마크 시스템을 개발하고자 했다.

## 왜 중요한가
AI가 생성한 텍스트를 안정적으로 탐지하면서도 모델 고유의 출력 품질과 다양성을 저해하지 않는 실용적인 해결책을 제시한다. 추측 디코딩과의 호환성 및 수학적 검증을 거쳐 실제 프로덕션 환경에 바로 적용할 수 있는 표준을 마련했다.
