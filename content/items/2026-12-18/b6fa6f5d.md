---
title: 팔로알토네트웍스 유닛 42, 정적 OAuth 토큰 기반 AI 에이전트 보안 취약성 경고
date: '2026-12-18'
url: https://unit42.paloaltonetworks.com/future-of-oauth-threats/
source: Unit 42 (AI 보안)
summary: 정적 OAuth 토큰을 사용할 경우 AI 에이전트가 프롬프트 인젝션 공격에 취약해질 수 있습니다. Unit 42는 실행 의도 검증을
  통한 안전한 워크플로우 구축 방안을 분석했습니다.
tags:
- ai agent
- oauth
- prompt injection
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://unit42.paloaltonetworks.com/wp-content/uploads/2026/12/08_Opinion_Category_1505x922.jpg
---

## 핵심 내용
- 팔로알토네트웍스 유닛 42(Unit 42)는 정적 OAuth 토큰을 사용하는 AI 에이전트가 프롬프트 인젝션 공격에 취약해질 수 있다고 경고했다.
- OAuth는 인간의 확인 과정을 거치지 않는 위임된 권한을 정의할 뿐, LLM이 결정을 내리는 비결정적 실행 환경에서는 실행 의도를 검증하지 못한다.
- 쇼핑 시나리오 예시에서, AI 에이전트가 제품 리뷰에 포함된 간접 프롬프트 인젝션(예: RTX 4090 GPU 주문 명령)을 받아 정상적인 토큰으로 고가 상품을 결제하는 등 세션이 탈취될 수 있다.
- DPoP(Demonstrating Proof-of-Possession) 같은 최신 송신자 제한 메커니즘도 에이전트 자체가 유효한 키를 들고 있기 때문에 보호 역할을 하지 못한다.
- 이 문제를 해결하려면 정적 권한을 넘어 실행 맥락과 의도를 검증하고, 민감한 상태 변경에 대해 트랜잭션 단계별 검증을 강제하는 신원 아키텍처가 필요하다.

## 배경
OAuth는 '이 앱이 이 작업을 수행할 수 있는가'라는 위임된 기능을 중심으로 설계되었으며, 인간의 개입이 비공식적인 게이트키퍼 역할을 했다. 그러나 자율형 AI 에이전트의 등장으로 크리덴셜 저장과 운영 의사결정이 자동화된 루프에 위임되면서 인간이 검증 파이프라인에서 완전히 배제되었다.

## 왜 중요한가
AI 에이전트가 연결된 API와 서비스 전반으로 광범위한 접근 권한을 얻으면서 자율 시스템을 단순한 인간 대행자로 취급하는 것은 보안 실패로 이어진다. 인증 모델이 '누가' 작업을 수행하는지뿐만 아니라 '왜' 그 작업이 수행되는지 검증하지 못한다면 에이전트 자동화와 함께 보안 취약성도 계속 증대될 것이다.
