---
title: Vercel Chat SDK, json-render 기반 생성형 UI 스트리밍 지원
date: '2026-11-08'
url: https://vercel.com/changelog/json-render-and-chat-sdk-agents
source: Vercel Blog
summary: Vercel의 Chat SDK가 json-render를 지원하여 에이전트 응답 과정에서 생성형 UI를 즉시 스트리밍할 수 있게 되었습니다.
  에이전트가 타입이 정의된 컴포넌트 규격에 맞춰 JSON을 작성하면 프론트엔드가 이를 즉각 카드 컴포넌트로 렌더링합니다. 텍스트 중심 챗봇을 넘어
  동적 인터랙티브 웹 UI를 제공하려는 에이전트 개발에 유용합니다.
tags:
- tooling
- agent
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://assets.vercel.com/image/upload/contentful/image/e5382hct74si/7GBRL4iPtI99gtYPzGUJgT/89543d900cd8337eb22bb11c9712218c/image.png
---

## 핵심 내용
- Vercel의 Chat SDK가 json-render를 지원하여 에이전트 응답 과정에서 생성형 UI를 즉시 스트리밍할 수 있게 되었다.
- 타입이 정의된 컴포넌트 카탈로그를 기반으로 에이전트가 JSON 스펙을 작성하면, json-render가 이를 Chat SDK 카드로 변환한다.
- 슬랙(Slack)의 Block Kit, 팀즈(Teams)의 Adaptive Cards 등 각 플랫폼의 네이티브 포맷으로 카드가 변환되어 게시된다.
- 카탈로그는 테이블, 차트, 버튼 등을 포함하며 별도의 메시지 형태별 도구를 구축하고 유지할 필요가 없다.
- `streamCard` 함수를 사용해 모델이 작성하는 동안 카드를 스트리밍할 수 있으며, 기본값으로 최대 500ms마다 업데이트가 전송된다.
- `toCard` 함수는 컴포넌트 스키마에 따라 각 요소의 속성을 검증하며, 유효하지 않은 스펙의 경우 `CardSpecError`를 발생시킨다.

## 배경
기존의 텍스트 중심 챗봇 인터페이스를 넘어, 에이전트 개발 시 동적이고 인터랙티브한 웹 UI를 즉각적으로 제공할 수 있는 요구가 커지고 있다. 이를 위해 플랫폼별 메시지 제한과 포맷에 맞춘 UI 컴포넌트 스트리밍 및 검증 기능이 필요해졌다.

## 왜 중요한가
실무 개발자는 별도의 UI 도구를 각각 만들고 유지보수할 필요 없이, 에이전트 응답에 맞춰 테이블이나 차트 같은 컴포넌트를 실시간으로 스트리밍하고 플랫폼별 제약까지 관리할 수 있다. 또한 스펙 검증 및 에러 처리 기능을 통해 모델이 올바른 JSON 스펙을 생성하도록 유도하여 안정적인 애플리케이션 개발이 가능하다.
