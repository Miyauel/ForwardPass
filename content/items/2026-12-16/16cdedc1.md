---
title: 애플 iOS 27.3, 실제 IP 주소 노출하는 iCloud 프라이빗 리레이 버그 재발견
date: '2026-12-16'
url: https://thehackernews.com/2026/12/apple-ios-273-brings-back-icloud.html
source: The Hacker News (AI 보안)
summary: 애플이 배포한 iOS 27.3 업데이트에서 iCloud Private Relay와 관련된 IP 주소 노출 버그가 다시 포함된 것으로
  확인되어 보안 주의가 요구됩니다.
tags:
- apple
- ios 27.3
- security vulnerability
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiN4tkekO8jaS3jwHrsY-hNnexOc4ue0Ow8k5Na_smjVcf4yDMwdirS_EDFfX-MxwKIQDB_MmFWM7_dK-RuA4djeLOe7KWHkI2I-f8fDz70cLxwdPM0soO4t1f_RXJYdAJtzaifq186n9wJFlfGimey1BRttpNWlVAu1tcXRgzpG5Xmx8jAJdtMgaMMZiCT/s1600/apple-ips.jpg
---

## 핵심 내용
- iOS 27.3이 출시되면서 보안 패치, Siri AI 개선, Health 앱 개편, Safari의 Adaptive Dark Mode와 Global Privacy Control 등 새로운 기능이 추가되었다.
- 이번 업데이트에 iCloud Private Relay의 실제 IP 주소가 WebTransport를 통해 유출되는 버그가 다시 포함돼, iOS 26.6.1·macOS 26.6.2에서 해결된 뒤 iOS 27.2.1까지 유지됐던 보안이 회귀(regression)했다.
- 보안 연구원 Talal Haj Bakry와 Tommy Mysk는 이 회귀를 "WebTransport가 프록시 구성을 우회해 실제 IP를 노출"한다고 설명했으며, 기존 커밋이 최신 코드 브랜치에 반영되지 않은 것으로 추정한다.
- iCloud Private Relay는 iCloud+ 구독 서비스의 일부로, 두 개의 릴레이를 이용해 Apple조차 사용자의 IP와 방문 사이트를 연결하지 못하도록 설계되었다.
- Apple은 iOS 26.6.1·iPadOS 26.6.1 릴리즈 노트(2026‑09‑14)에서 "Private Relay가 켜진 상태에서도 웹사이트가 사용자의 IP를 확인할 수 있다"는 경고를 남겼다.
- 현재 공식 패치가 나오기 전까지는 Lockdown Mode를 활성화해 WebTransport 자체를 차단하는 것이 주요 완화책이다.

## 주요 수치
**버전별 버그 현황**
| 버전 | CVE 식별자 | CVSS 점수 | 상태 |
|------|------------|-----------|------|
| iOS 27.3 | CVE-2026-65352 | 4.3 | 회귀 (IP 유출) |
| iOS 26.6.1 | CVE-2026-65352 | 4.3 | 수정 (IP 유출 방지) |
| iOS 27.2.1 | - | - | 정상 (버그 없음) |

## 배경
iCloud Private Relay는 사용자의 IP 기반 추적을 방지하기 위해 두 단계 릴레이 구조를 채택한 프라이버시 서비스이며, iCloud+ 구독자에게 제공된다. 2026년 8월, 연구진은 DNS prefetching, WebAuthn 관련 요청, WebTransport 등 세 경로를 통해 실제 IP가 노출될 수 있음을 보고했다.

## 왜 중요한가
iOS 27.3에서 재발한 IP 유출은 프라이버시 보호를 전제로 한 Private Relay의 핵심 가치를 훼손한다. 특히 WebTransport를 활용하는 최신 웹 애플리케이션에서 사용자의 실제 위치가 드러날 위험이 커져, 보안 패치가 배포될 때까지 Lockdown Mode와 같은 임시 방어 수단이 필요하다.
