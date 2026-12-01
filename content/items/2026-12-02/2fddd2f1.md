---
title: AWS, 형식 논리를 활용한 AI 에이전트 안전성 통제 도구 발표
date: '2026-12-02'
url: https://spectrum.ieee.org/aws-greenlight-formal-logic-agents
source: IEEE Spectrum AI
summary: 기업들이 다양한 분야에 AI 에이전트를 도입하는 가운데, AWS가 에이전트의 예기치 않은 오작동을 방지하기 위해 형식 논리 기반의
  통제 도구를 선보였습니다.
tags:
- aws
- ai agents
- formal logic
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://spectrum.ieee.org/media-library/abstract-flowchart-with-pixelated-neon-shapes.jpg?id=68805846&width=1200&height=600&coordinates=0%2C312%2C0%2C313
---

## 핵심 내용
- AWS가 개발자의 평문 규칙을 수학적으로 검증 가능한 정책으로 변환해 AI 에이전트의 오작동을 방지하는 신규 도구 'Greenlight'를 발표함.
- Greenlight는 AI 코딩 어시스턴트(Claude Code, Codex, Kiro 등)의 플러그인으로 작동하며, 에이전트의 문서를 읽고 자연어로 규칙을 제안한 뒤 배경에서 Dogwood 언어로 공식 정책을 작성함.
- 에이전트는 외부 세계에 영향을 미치는 모든 행동(API 호출, 파일 작성 등)을 차단하는 소프트웨어 샌드박스 'Strands Box' 내에서 실행됨.
- Dogwood 언어로 작성된 규칙은 기계 검증 가능한 수학적 증명 언어인 Lean으로 변환되며, 자동 추론 엔진을 통해 허점을 검사한 뒤 SQL로 컴파일되어 런타임에 에이전트의 행동을 제어함.
- 에이전트의 결정에는 감사 가능한 증명이 포함될 수 있으며, 툴 호출 시 처리 지연 시간은 대개 수십 밀리초(millisecond) 수준임.

## 배경
기업들은 고객 서비스부터 소프트웨어 엔지니어링까지 다양한 분야에 AI 에이전트를 도입하고 있으나, 대형 언어 모델(LLM) 기반인 에이전트의 확률적 특성 때문에 예측 불가능한 오작동을 막기 어렵다. 기존에는 에이전트의 행동을 엄격히 제한하거나 사람이 직접 중요한 단계를 승인해야 했으며, 이는 유용성을 떨어뜨리고 관리자에게 피로감을 주는 원인이 되었다.

## 왜 중요한가
전문 수학자가 필요했던 형식 논리 기반의 검증 방법을 자연어 인터페이스를 통해 일반 사용자도 활용할 수 있게 만들어, 에이전트 거버넌스의 새로운 대안을 제시한다. 오류 허용 범위가 낮은 금융 및 의료 등의 핵심 비즈니스 프로세스에서 에이전트를 안전하게 운영하는 데 기여할 수 있다.
