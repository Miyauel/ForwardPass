---
title: OpenAI, MCP 파일시스템 도구 'mcpfs' 공개
date: '2026-12-06'
url: https://github.com/openai/mcpfs
source: Hacker News
summary: 오픈AI가 모델 Context Protocol(MCP) 기반의 파일시스템 관리 도구 'mcpfs'를 공개했다. 개발자들이 파일 시스템과
  상호작용하며 에이전트 작업을 수행할 수 있도록 지원한다.
tags:
- openai
- mcp
- developer tools
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/d42852e6b31da5dec757b4a112a633e16f69e48558c61daad90ec03c770dad07/openai/mcpfs
---

## 핵심 내용
- 오픈AI가 모델 Context Protocol(MCP) 서버를 읽기 전용 파일시스템으로 노출하는 개발자 데모 도구 'mcpfs'를 공개했다.
- Linux FUSE(`mcpfs-fusefs`) 또는 vhost-user virtio-fs(`mcpfs-virtiofs`)를 사용하여 로컬이나 가상머신(VM) 게스트에 마운트할 수 있다.
- MCP 도구는 실행 가능한 Bash 스크립트로 제공되며, 리소스와 스킬 파일은 일반적인 유닉스 도구로 열 수 있다.
- 프로덕션 환경용이 아니며, 신뢰할 수 있는 MCP 서버에만 사용할 것을 권장한다.
- 모든 서버는 마운트 시 64 MiB의 카탈로그 예산과 최대 262,144개의 노드 제한을 공유한다.

## 주요 수치
**어댑터 및 서버 구성 매핑**

| 어댑터 | 단일 MCP 서버 | 다중 MCP 서버 |
|---|---|---|
| FUSE | fuse-single | fuse-multi |
| QEMU virtio-fs | qemu-single | qemu-multi |

**서버 마운트 인수**

| 서버 | `mount` 이후 인수 |
|---|---|
| 스트리밍 가능한 HTTP (요청 범위 SSE 포함) | `https://host.example/mcp /tmp/mcp` |
| 로컬 stdio (인증된 브리지 포함) | `stdio:// /tmp/mcp -- program arg1 arg2` |
| 템플릿 또는 미등록 URI의 구체적인 리소스 | `https://host.example/mcp /tmp/mcp --resource 'records://team/42'` |

## 왜 중요한가
개발자들이 표준 파일시스템 인터페이스와 유닉스 도구를 통해 MCP 서버, 리소스, 도구, 스킬과 상호작용할 수 있게 함으로써 AI 에이전트 작업과 워크플로우를 더욱 직관적으로 테스트하고 관리할 수 있게 한다.
