---
title: 퍼플렉시티와 AI 모델 능력 평가
date: '2026-11-23'
url: https://openai.com/index/perplexity-and-intelligence
source: OpenAI News
summary: 오픈AI는 퍼플렉시티를 모델 개발사 간 진전 비교와 공동 안전 기준에 활용하자고 제안하며 내부 사전학습 평가 수치를 공개했습니다.
  사전학습의 예측 성능 향상으로 새로운 능력이 나타나는 임계점 연구에 활용될 수 있습니다.
tags:
- openai
- perplexity
- model evaluation
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://images.ctfassets.net/kftzwdyauwt9/6rIIhCRSKrhIfe385Onmcz/aca2d190553c62fd5d49efb5d5ce1eb6/perplexity-and-intelligence-social.png?w=1600&h=900&fit=fill
---

## 핵심 내용
- 오픈AI는 모델 개발사 간 진전 비교와 공동 안전 기준 마련을 위해 퍼플렉시티(Perplexity)를 지표로 활용하자고 제안하며 내부 사전학습 평가 수치를 공개했다.
- 퍼플렉시티는 모델이 다음 토큰을 얼마나 잘 예측하는지 측정하며, 낮을수록 더 나은 예측을 의미한다.
- GPT-3.5는 주요 평가 데이터셋에서 log-perplexity 약 0.99를 기록하며 유창한 대화 능력을 보였다.
- GPT-4는 약 0.91의 log-perplexity를 기록하며 연쇄적 사고(Chain-of-Thought) 추론을 생산적으로 활용했다.
- 손실값(Loss)이 0.8 아래로 떨어지면서 사이버 보안 및 수학 같은 분야에서 혁신적인 능력이 나타났으며, 0.68~0.7 log-perplexity 구간 진입 시 추가적인 변혁적 능력이 기대된다.

## 주요 수치

**오픈아이(OpenAI) 모델별 Log-Perplexity 및 주요 능력**

| 모델명 | Log-Perplexity | 주요 특징 및 능력 |
| :--- | :--- | :--- |
| GPT-2 | 구형 데이터셋 기준 최신 기록 | 일관된 단락의 텍스트를 지속적으로 형성 가능 |
| GPT-3 | - | 주어진 몇 가지 예제를 바탕으로 문맥 내 학습 가능 |
| GPT-3.5 | ~0.99 | 유창한 대화 가능, 초기 ChatGPT의 기반 |
| GPT-4 | ~0.91 | 연쇄적 사고(Chain-of-Thought) 추론의 생산적 활용 |
| 최신 모델 | <0.8 | 사이버 보안 및 수학 분야에서 변혁적 능력의 출현 |
| 향후 모델 | ~0.68 - 0.7 (예상) | 추가적인 변혁적 능력 기대 구간 |

## 배경
현대 인공지능은 대규모 컴퓨터를 사용해 비정형 데이터셋으로 모델을 사전학습(pretraining)한 뒤 프롬프팅, 미세조정, 강화학습 등을 적용해 잠재 능력을 이끌어내는 방식으로 구축된다. 오픈AI는 이러한 사전학습 진전 속도를 추적하는 핵심 척도로 퍼플렉시티를 활용할 것을 주장하며, 경쟁사들에게 개발 위치가 노출될 우려에도 불구하고 산업 전반의 공동 안전 기준 확립을 위해 내부 측정치를 공개했다.

## 왜 중요한가
실무 개발자 관점에서 퍼플렉시티는 모델의 전반적인 지능 향상과 새로운 능력이 나타나는 임계점을 예측하는 데 중요한 기준이 된다. 향후 산업계가 공통의 안전 표준과 개발 한계(common limits)를 설정하는 데 있어 개발사 간 투명성을 높이고 객관적인 비교 지표로 활용될 수 있다.
