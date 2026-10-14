---
title: 공개 OpenAI 모델로 $250k 크롬 익스플로잇 제작
date: '2026-10-15'
url: https://thehackernews.com/2026/10/researchers-used-public-openai-model-to.html
source: The Hacker News (AI 보안)
summary: 보안 회사 XBOW의 팀이 공개된 OpenAI 모델을 이용해 크롬의 세 가지 ранее unknown 버그를 연결한 공격 체인을 만들어,
  사용자가 웹 페이지를 로드할 때 Windows에서 임의 코드 실행이 가능한 익스플로잇을 6일 만에 구축했다.
tags:
- security
- exploit
- chrome
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiLXn6RSZOSq2StbSf2fHVaHwVEetIYN0wGfuaIcyaEnwSnXLaY1FBfSKPFzzQuKvtpRygCR7AvNixA-SCkIA98QjnT7gE2UWYtoiZLs5VxQC8KTSJwwlcP0helOb3F4hbSo4uqITjJYPiZHSSuKkm1O_BXFYeyEU7koe_77QSmKbU33o5hteBC5-0dxrs/s1600/chrome-exploit.jpg
---

## 핵심 내용
- XBOW 팀은 공개된 OpenAI GPT‑5.6 Sol 모델을 활용해 3개의 알려지지 않았던 Chrome 버그를 연결, 웹 페이지만 로드하면 Windows에서 임의 코드가 실행되는 완전 체인을 6일 만에 구축했다.
- Google은 모든 버그를 확인·수정하고, 완전 체인 익스플로잇에 대해 XBOW에 최고 $250,000 보상을 지급했다.
- 두 버그는 Chrome 152.0.7977.65(2024‑08‑25)와 152.0.7977.82(2024‑09‑03)에서 각각 고정되었으며, 전체 체인은 Chrome의 이중 샌드박스를 모두 우회해 시스템 수준 실행을 달성했다.
- 6일 동안 소요된 AI 연산 비용은 약 $40,000이며, 이전에는 4인 팀이 6‑9개월이 걸리던 작업을 2개월, 최종 체인은 6일에 완성했다.
- 해당 취약점이 수정되기 전에는 Windows에서 Chrome을 사용하는 약 10억 명이 위험에 노출된 것으로 추정된다.

## 주요 수치
**보상 및 비용**
| 항목 | 금액/기간 |
|---|---|
| 보상금 | $250,000 |
| AI 연산 비용 | $40,000 |
| 구축 기간 | 6일 |
| 위험에 노출된 사용자 수 | 약 1 billion |

**버그 상세**
| 단계 | 위치 | CVE | 고정 버전 |
|---|---|---|---|
| 1 | V8, Chrome's JavaScript engine | CVE-2026-85045 | 152.0.7977.82 (Sep 3) |
| 2 | Animated‑WebP image decoder | No public identifier listed | Chrome 152 cycle |
| 3 | Crashpad, Chrome's crash handler | CVE-2026-78952 | 152.0.7977.65 (Aug 25) |

## 배경
Chrome은 웹 페이지 코드를 두 개의 중첩 샌드박스 안에서 실행해 악성 페이지가 시스템에 도달하지 못하도록 방어한다. 기존에는 전체 체인 익스플로잇을 만들려면 수개월과 다수의 연구원이 필요했지만, 이번 사례는 AI 활용으로 그 기간을 크게 단축시켰다.

## 왜 중요한가
실무 개발자는 AI가 보안 취약점 탐색·증명 과정을 자동화하면서 공격 비용과 시간이 급격히 낮아지는 현실을 인식해야 한다. 이는 기존 방어 체계가 충분히 빠르게 패치를 적용하지 못하면 대규모 사용자에게 즉시 위협이 될 수 있음을 의미한다. 따라서 샌드박스 설계 강화와 AI 기반 위협 모델링을 통한 사전 방어가 필수적이다.
