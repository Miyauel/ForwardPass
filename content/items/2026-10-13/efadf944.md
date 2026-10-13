---
title: 'web-edit 0.1a0: LLM 없이 자격 증명 파일 직접 편집'
date: '2026-10-13'
url: https://simonwillison.net/2026/Oct/12/web-edit/
source: Simon Willison
summary: Codex Remote를 사용하던 중 자격 증명 파일을 LLM을 거치지 않고 바로 편집할 수 있는 웹 에디터 도구가 출시됐다. PID
  표시 기능도 추가되어 프로세스 관리가 용이해졌다.
tags:
- tool
- codex
- security
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/openrouter/openrouter/free
image: https://static.simonwillison.net/static/2026/web-edit-card.jpg
---

## 핵심 내용
- 2026 년 10 월 12 일, Codex 와 GPT-6 Astra Extra High 를 활용해 Python 웹 앱 'web-edit 0.1a0'을 제작했다.
- 폴더 내 파일을 조회하고 편집할 수 있는 웹 UI 를 제공하는 도구로, 자격 증명 파일 등을 LLM 을 거치지 않고 직접 수정하기 위해 개발되었다.
- Tailscale 네트워크를 통해 실행되도록 의도되었으며, 에이전트가 앱을 시작하면 사용자는 Tailscale 네트워크를 통해 폰에서 직접 파일을 편집할 수 있다.
- 파일 편집 기능에는 CodeMirror 6 가 사용되었다. Monaco 를 고려했으나 아직 모바일 경험이 좋지 않아 선택하지 않았다.
- 해당 게시물은 12th October 2026 에 등록되었으며, 최근 기사 목록에는 Python 3.15 및 Claude Haiku 5.5 관련 글이 포함되어 있다.

## 배경
- 작성자는 Codex Remote 를 사용해 폰으로 프로젝트 작업을 하던 중, 자격 증명 파일을 LLM 을 거치지 않고 바로 편집하고 싶다는 필요를 느꼈다.
- 기존 방식은 자격 증명 정보를 LLM 으로 다시 보내는 라운드트립 과정이 필요했는데, 이를 우회하기 위한 도구를 직접 구축하게 되었다.
- 이를 위해 에이전트가 앱을 시작하고 사용자가 Tailscale 네트워크로 접속하는 구조로 설계되었다.

## 왜 중요한가
- 개발자는 민감한 자격 증명 파일을 AI 모델에 전달하지 않고도 안전한 환경에서 직접 수정할 수 있다.
- Tailscale 기반의 웹 UI 를 통해 원격 에이전트 환경에서도 모바일 기기에서 파일 관리를 즉시 수행할 수 있어 워크플로우가 간소화된다.
- 모바일 기기에서 직접 파일을 편집할 수 있어 원격 작업 시 편의성이 크게 향상된다.
