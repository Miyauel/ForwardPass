---
title: 구글, 사이버 보안 특화 AI 모델 '제미나이 티타늄' 출시
date: '2026-12-17'
url: https://www.aitimes.com/news/articleView.html?idxno=218530
source: AI타임스
summary: 구글이 소프트웨어 취약점 발견, 해킹 가능성 검증, 보안 패치 작성을 자동화하는 사이버 보안 특화 AI 모델 '제미나이 티타늄'을
  출시했습니다. 주요 평가에서 클로드 미소스를 앞섰으며, 악용 방지를 위해 검증된 파트너에게만 제공됩니다.
tags:
- google
- gemini titanium
- cybersecurity
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://cdn.aitimes.com/news/photo/202612/218530_223186_4121.jpeg
---

## 핵심 내용
- 구글이 사이버 보안 특화 AI 모델 **Gemini Titanium**을 출시해 취약점 발견, 악용 가능성 검증, 보안 패치 작성을 자동화한다.
- 벤치마크에서 ExploitBench PLUS 성공률 63.5%를 기록해 Gemini 4 Neon(7.7%), GPT‑6.2 Astra(40.4%), Claude Miso 5.2(36.5%) 등을 앞섰으며, SEC‑Bench Pro 92.2%, CWE‑Bench v2 77.1%를 달성했다.
- 크롬 보안팀이 Chromium에서 140개의 신규 취약점을 발견했으며, 외부 연구팀 5곳에 48시간 제공해 100개 이상의 제로데이 취약점을 찾아냈다.
- 인수한 클라우드 보안 기업 **Wiz**와 협업해 기존 AI 에이전트가 370시간 이상 걸리는 작업을 Gemini Titanium은 15분 만에 수행했다.
- 모델은 검증된 파트너와 핵심 인프라 운영 기관에만 제공되며, API 가격은 100만 토큰당 입력 $6, 출력 $30으로 Gemini 4 Neon의 2배이다.

## 주요 수치

**벤치마크 성능**

| 모델 | ExploitBench PLUS 성공률 | SEC‑Bench Pro | CWE‑Bench v2 |
|------|--------------------------|--------------|--------------|
| Gemini Titanium | 63.5% | 92.2% | 77.1% |
| Gemini 4 Neon | 7.7% | - | - |
| GPT‑6.2 Astra | 40.4% | - | - |
| Claude Miso 5.2 | 36.5% | - | - |

**API 가격**

| 입력 토큰당 가격 | 출력 토큰당 가격 | 비교 모델 |
|----------------|----------------|----------|
| $6 / 1M 토큰 | $30 / 1M 토큰 | Gemini 4 Neon (절반) |

## 배경
일반 범용 AI 모델은 사이버 방어에 필요한 수준을 충족하지 못해, 보안 전용 모델 개발이 요구되고 있다. 구글은 3월에 클라우드 보안 기업 Wiz를 320억 달러에 인수해 이번 모델 개발에 활용했다.

## 왜 중요한가
Gemini Titanium은 기존 AI보다 훨씬 높은 취약점 탐지·패치 자동화 능력으로 핵심 인프라 보호에 새로운 도구를 제공한다. 동시에 접근을 제한함으로써 악용 위험을 최소화하려는 전략은 AI 보안 경쟁 구도를 크게 바꿀 전망이다.
