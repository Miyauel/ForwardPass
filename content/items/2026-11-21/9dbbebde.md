---
title: LLM 연동 기능 갖춘 신종 안드로이드 멀웨어 'Bazuka' 발견
date: '2026-11-21'
url: https://thehackernews.com/2026/11/bazuka-android-malware-uses-fake-screen.html
source: The Hacker News (AI 보안)
summary: 사이버 보안 연구원들이 대규모 피해자 관리와 제어를 위해 LLM 통합 기능을 제공하는 'Bazuka'라는 신종 안드로이드 멀웨어 프레임워크를
  공개했습니다.
tags:
- malware
- android
- ai security
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhMs4vBdivbF3Y-4yd3PWqjSTuG2PPDvCemM211pzVl2Jhkus9d14_2MzRgdrlNhRxaHa_2rlIN34kUGHAlV_Y2dMnfmYGlUEzUcab0c_s3N8Zoe8P3rcJ-RJmo2luVci9bVqmwtFhpL4rfR2Uo-ZwvqfqFMwRb_3WwoOvFIaunPd7WMOJ4yW9rjbHEKDwf/s1600/android-malware.jpg
---

## 핵심 내용
- 네덜란드 모바일 보안 기업 ThreatFabric은 2026년 10월 말 NFC 릴레이 뱅킹 트로이목마를 조사하던 중 'Bazuka'라는 신종 안드로이드 멀웨어 프레임워크를 발견했다.
- Bazuka는 드로퍼/다운로더, 코어, 그리고 오버레이, 키로깅, 2FA 및 SMS 가로채기, 원격 제어, 암호화폐 주소 스와핑 등을 포함하는 23개의 모듈로 구성된 풀 멀웨어 프레임워크다.
- 제어판에 인공지능(AI)과 LLM 통합 기능을 제공하여 공격자가 관심 있는 피해자를 식별하고 감염을 관리할 수 있도록 지원하며, 로컬 호스팅 모델과 API 접근 모델을 모두 지원한다.
- 멀웨어의 드로퍼 중 하나는 프리미엄 어른용 TikTok 버전(패키지명: `com.tiktok.premium`)으로 위장하여 배포된다.
- Zimperium zLabs 연구팀은 최근 또 다른 안드로이드 멀웨어인 'ArcticRAT'을 상세히 분석했으며, 이 멀웨어 역시 129개의 명령어를 지원하고 탈취한 SMS 및 앱 데이터에서 고가치 금융 정보를 추출하기 위해 LLM API를 통합하고 있다고 밝혔다.

## 주요 수치

**Bazuka 및 ArcticRAT 주요 특징 비교**

| 멀웨어 이름 | 발견 시기 / 발표처 | 지원 모듈 또는 명령어 수 | 주요 특징 및 AI/LLM 활용 |
| --- | --- | --- | --- |
| Bazuka | 2026년 10월 말 / ThreatFabric | 23개 모듈 | LLM을 통한 피해자 스코어링 및 관리, 무선 디버깅(Wireless Debugging) 악용, 23개 데이터/암호화폐 탈취 모듈 탑재 |
| ArcticRAT | 2026년 2월(최근) / Zimperium zLabs | 129개 명령어 | LLM을 활용해 SMS 및 설치된 앱 데이터를 파싱·분석, 블랙 스크린 오버레이 및 VPN을 통한 탐지 회피 |

## 배경
사이버 보안 연구원들은 대규모 피해자 관리와 제어를 위해 LLM 통합 기능을 탑재한 안드로이드 멀웨어 프레임워크들을 잇달아 발견했다. 이들 악성코드는 소셜 미디어 광고, 스미싱, 위장 사이트 등을 통해 유포되며, 안드로이드 접근성 서비스와 무선 디버깅 기능을 악용해 기기를 완전히 장악한다.

## 왜 중요한가
모바일 멀웨어가 단순한 정보 탈취를 넘어 LLM을 제어판과 데이터 추출 파이프라인에 직접 통합하여 타겟을 자동으로 선별·분석하는 고도화된 단계로 진화하고 있음을 보여준다. 실무 개발자와 보안 담당자는 안드로이드 접근성 서비스 및 무선 디버깅 권한 남용을 탐지하고 차단하는 방어 체계를 강화해야 한다.
