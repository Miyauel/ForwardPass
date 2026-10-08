---
title: 터미널 코딩 에이전트 Pi 1.0 출시, Codemode·가상 모델 지원
date: '2026-10-02'
url: https://news.hada.io/topic?id=34632
source: GeekNews
summary: Earendil이 여러 모델을 지원하는 미니멀 터미널 코딩 에이전트 Pi 1.0을 MIT 라이선스로 내놨다. JavaScript로
  도구 호출을 조합하는 Codemode, 여러 모델을 하나처럼 묶는 가상 모델, 장시간 작업용 실험 패키지 Pi Durable이 함께 나왔다.
tags:
- agent
- coding
- open-source
by: claude
detailBy: claude
image: https://social.news.hada.io/topic/34632?v=715c514c9430929762e137c28f4626be
---

## 핵심 내용
- Pi는 주요 모델 제공업체의 최신 모델을 쓰는 터미널 코딩 에이전트로, 매주 **수십만 명**이 사용한다. 수개월간의 이슈·PR을 반영해 1.0으로 안정화했다.
- **Codemode**: JavaScript로 여러 도구 호출을 조합하는 실행 공간이다. MCP 도구와 Jev 같은 비LLM 결정 모델, 이미지 모델을 기본 지원한다.
- 확장 기능으로 **가상 모델**을 만들 수 있다. 데모에서는 router/auto 모델이 Claude Opus로 계획하고, Jev가 구현 단계 진입을 감지하면 GPT 6 Luna로 넘겼다. `/session`으로 모델별 비용과 캐시 사용량을 확인한다.
- 도구 **지연 로딩**, Anthropic 모델 **캐시 워밍**, 대화 도중 시스템 메시지(지침·도구) 변경을 지원하고, 새 TUI 테마와 전체 화면 기본 모드를 넣었다.
- 터미널 밖에서 오래 이어지는 대화·작업용 실험 패키지 **Pi Durable**을 따로 공개했다. npm의 `@earendil-works/pi-durable`, `@earendil-works/pi-ai`, `@earendil-works/chord`로 설치한다.
- 두 프로젝트 모두 **MIT** 라이선스이며, Pi는 셸·Windows PowerShell 설치 스크립트를 제공한다.

## 배경
Pi는 새 기능이 실제 가치를 입증할 때까지 기다렸다가 복잡도와 비교해 도입하는 최소주의를 원칙으로 삼는다. 이번에도 채택하지 않은 기능이 훨씬 많았다고 밝혔다.

## 왜 중요한가
여러 모델과 결정 모델을 한 세션에서 역할별로 섞는 구성이 오픈소스 에이전트에서 기본 기능이 됐다. 비용·캐시를 직접 확인하며 모델 조합을 실험할 수 있다.

> 출처: GeekNews 요약(원문 Pi 1.0 발표)을 바탕으로 정리했다.
