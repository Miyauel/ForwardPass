---
title: 소닉월, AI 기반 공격 위협 속 세대 6 방화벽 보안 패치 중단 및 즉시 교체 권고
date: '2026-11-21'
url: https://thehackernews.com/2026/11/sonicwall-warns-gen-6-firewalls-wont.html
source: The Hacker News (AI 보안)
summary: 소닉월이 AI 기반 자동화 공격의 위험성을 인용하며, 구형 세대 6 방화벽 사용 고객들에게 즉각적인 기기 교체와 인터넷 에지 노출
  중단을 촉구했다. 치명적인 결함에 대해서도 더 이상 보안 패치가 제공되지 않아 각별한 주의가 요구된다.
tags:
- cybersecurity
- firewall
- ai-assisted attacks
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiGn5oji8gd4l_d6wKemSflqTX-q-eiuu4CbbV2ROvzK6Gzpeq8zPsQyGb-UO80f_M8L2pDNNyNqF1ZIdyMPGReyW0KmPb7uuAuRu1M-ZVyNu-GJvx1CRaBsaEOVjV-asFG0P__0MK0Jp3WPJmcNxATiSd6NeBzcCmy-6dLvS5yvpen0cRrwLZvgVpYAvn0/s1600/sonicwall.jpg
---

## 핵심 내용
- SonicWall은 Generation 6 방화벽을 사용 중인 모든 고객에게 즉시 퇴역 및 교체를 권고하고, Gen 8 방화벽(SonicOS 8)으로 마이그레이션할 것을 권장합니다.
- AI‑지원 자동화 공격으로 지원 종료된 엣지 장치를 빠르게 탐지·악용할 수 있어, 인터넷에 노출된 Gen 6 방화벽은 고위험 노출로 간주됩니다.
- SonicWall은 Gen 6 제품에 대해 보안 패치를 더 이상 제공하지 않으며, 심각한 결함도 포함됩니다.
- Google Mandiant의 M‑Trends 보고서(2026‑03)에서는 평균 취약점 악용 시간이 -7 일로 전환됐으며, 2018년 63 일, 2024년 -1 일에서 크게 감소했습니다.
- Cisco Talos 2025 Year in Review 보고서는 전체 CVE 중 23 %가 VPN 어플라이언스, 차세대 방화벽(NGFW) 등 네트워크 장비에 직접 영향을 미친다고 밝혔습니다.

**## 주요 수치**
**평균 취약점 악용 시간**
| 연도 | 평균 취약점 악용 시간 |
|------|-------------------|
| 2018 | 63 days |
| 2024 | -1 day |
| 2026 | -7 days |

**네트워크 장비 CVE 영향 비율**
| 보고서 | 네트워크 장비에 직접 영향을 미치는 CVE 비율 |
|--------|----------------------------------------|
| Cisco Talos 2025 Year in Review | 23 % |

## 배경
최근 위협 행위자들은 자동화와 AI를 활용해 인터넷에 노출된 지원 종료 장치를 스캔·취약점 분석·악용까지의 시간을 크게 단축하고 있습니다. 이러한 추세는 엣지 장치가 초기 침투 지점으로 활용되는 사례를 급증시키고 있습니다.

## 왜 중요한가
실무 개발자는 방화벽이 기업 네트워크의 첫 방어선이라는 점을 고려해, 지원 종료된 Gen 6 장치를 즉시 교체하지 않으면 AI 기반 공격에 의해 신속히 침투당할 위험이 있습니다. 또한 패치가 제공되지 않으므로 보안 사고 시 데이터 유출·랜섬웨어 등 심각한 비즈니스 영향을 초래할 수 있습니다.
