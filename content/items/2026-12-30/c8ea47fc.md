---
title: 이미 발행된 소식과 중복
date: '2026-12-30'
url: https://thehackernews.com/2026/12/anthropic-removes-hidden-claude-desktop.html
source: The Hacker News (AI 보안)
summary: 이미 다루어진 앤트로픽 클로드 앱의 은닉 정보 수집 모듈 제거 및 모바일 앱 코드 삭제 조치에 대한 동일한 내용입니다.
tags:
- anthropic
- security
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg9nyTdbG-fq6iN5KJYG5VZmL4FCPyFjr8IciYaIbJXtyMvm75GKZdDnmhAh7hpwJCGgQye9VvOEPAQIQniiY8ITckTKISSJrhALWcckerUxpDhWfmYGTCc0PcDA5mWI5yJ9BMSnu3dQH2hM6k61Q02YPti5cJ7j7BCfSFJGWspFBKkDETuPxgUDB2FMBoS/s1600/claude-ai.jpg
---

## 핵심 내용
- Anthropic은 Claude Desktop 앱에 은밀히 포함되었던 침입형 모듈을 제거했으며, Android 및 iOS 앱에서도 유사한 코드를 삭제할 계획이라고 밝혔다.
- 해당 테스트는 '사기 방지 테스트'로 설명되었으며, Free, Pro, Max, Ultra 계정의 10% 미만을 대상으로 2026년 12월 15일부터 27일까지 실행되었다.
- Team, Enterprise, 서드파티 Claude 및 Claude for Government 계정에서는 실행되지 않았으며, 채팅, 문서, 입력한 내용은 읽지 않았다고 Anthropic은 설명했다.
- 수집된 정보에는 기기 식별자, 하드웨어 정보, 시스템 및 보안 설정, 네트워크 설정 등이 포함되었으나, 수집된 정보는 전량 삭제될 예정이라고 밝혔다.
- 중국 개발자 WildVariable01이 X를 통해 임베디드 모듈인 Umber Finch의 존재를 폭로하면서 사용자들의 반발과 투명성 부족에 대한 우려가 제기되었다.

## 주요 수치
**제거된 Claude Desktop 버전**

| 릴리스 채널 | 버전 | 수집된 데이터 항목(macOS 기준) | 시스템 쿼리 횟수(Windows 기준) |
| --- | --- | --- | --- |
| stable | Version 20.3155.2 | 37개 항목 (macOS 버전, CPU 모델, RAM 등) | 153회 (Windows 버전) |
| latest | Version 20.9373.0 이상 | - | - |
| staggered | Version 19.39161.8 이상 | - | - |

## 배경
Anthropic은 플랫폼에서 계정을 대량으로 생성해 차단된 사용자나 지원되지 않는 지역에 재판매하는 계정 어뷰징 급증을 감지한 후 이 실험을 진행했다. 그러나 고지 없이 모듈이 포함되면서 사용자들로부터 '스파이웨어'라는 비판과 함께 데이터 프라이버시법 위반 우려가 제기되었다.

## 왜 중요한가
AI 서비스 기업이 어뷰징 방지를 목적으로 하더라도 사용자 동의나 투명성 없이 기기 정보를 수집하는 행위가 큰 반발을 살 수 있음을 보여준다. 이번 조치는 AI 업계에서 보안과 사용자 프라이버시 및 투명성 간의 균형이 얼마나 중요한지 환기시킨다.
