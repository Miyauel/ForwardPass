---
title: '토스 테크: 망분리 금융 환경을 위한 AI 에이전트 플랫폼 격리 및 세션 설계기'
date: '2026-11-11'
url: https://toss.tech/article/agent-platform-foundation
source: 토스 테크
summary: 토스가 금융권의 엄격한 망분리 규제를 준수하면서도 자율 에이전트를 안전하게 구동하기 위한 플랫폼 아키텍처를 공유했습니다. 에이전트의
  코드 실행과 도구 호출은 안전하게 마이크로 격리하고, 상태와 컨텍스트는 장시간 세션으로 연속성 있게 유지하는 실무 구현 기법을 소개합니다.
tags:
- agent
- infra
- security
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://static.toss.im/disposables/contents/agent_platform.png
---

## 핵심 내용
- 토스는 「전자금융감독규정」의 망분리 요건에 따라 내부망과 인터넷 업무 환경을 분리해 운영하고, 에이전트가 내부망에서 코드를 실행하도록 설계했습니다.
- 에이전트 코드는 OpenSandbox와 bubblewrap을 활용해 Linux namespace(PID, 파일시스템, 네트워크)로 격리하고, 권한을 낮춘 사용자와 capability 제거로 안전성을 확보했습니다.
- Workspace당 하나의 Kubernetes Pod를 재사용하고, 각 에이전트 하네스마다 별도 namespace를 적용해 파일·통신 경로를 제한하며, 읽기 전용 마운트와 허용 폴더만 연결했습니다.
- 작업 파일과 대화 상태는 Persistent Volume에 저장해 Pod가 교체되거나 장애가 발생해도 세션을 이어갈 수 있게 했으며, 하네스는 저장된 상태와 세션 ID를 그대로 재사용합니다.
- 실제 API 키와 같은 인증정보는 OpenSandbox 인증 프록시가 대신 주입하고, 하네스는 키를 직접 접근하지 않으며 통신은 Runtime HTTP 프록시와 Unix 도메인 소켓을 통해 제한합니다.

## 배경
토스는 금융권의 엄격한 망분리 규제로 내부망에 저장된 데이터가 외부로 이동되지 못하는 상황에서, 기존에 사람이 수행하던 데이터 조회·가공 작업을 AI 에이전트가 자동화하도록 플랫폼을 설계했습니다.

## 왜 중요한가
실무 개발자는 규제 환경에서도 AI 에이전트를 안전하게 운영하려면 코드 실행 격리, 파일·네트워크 접근 제한, 그리고 세션 연속성을 보장하는 인프라가 필수입니다. 토스의 설계는 이러한 요구를 Kubernetes와 오픈소스 샌드박스를 결합해 구현함으로써, 금융 서비스와 같은 고보안 영역에서도 AI 자동화를 실현할 수 있는 실용적인 청사진을 제공합니다.
