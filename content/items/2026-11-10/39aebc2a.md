---
title: ChatGPT Desktop, 로컬 SSH 에이전트를 원격 머신으로 전달하는 보안 문제 노출
date: '2026-11-10'
url: https://news.hada.io/topic?id=36887&utm_source=geeknews&utm_medium=rss&utm_campaign=news
source: GeekNews
summary: ChatGPT Desktop이 원격 머신으로 SSH 에이전트를 자동 포워딩하여 사용자 로컬 SSH 자격 증명으로 인증을 수행하는 동작이
  확인되었습니다. 이로 인해 에이전트 환경에서 비인가 코드가 실행될 경우 사용자의 프라이빗 GitHub 저장소 푸시 등 심각한 권한 남용이 발생할
  수 있습니다.
tags:
- security
- agent
- tooling
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://social.news.hada.io/topic/36887?v=e0c03142d59cc0a5d4377ca3b8855a7d
---

## 핵심 내용
- ChatGPT Desktop은 사용자의 SSH 에이전트를 원격 머신으로 전달합니다.
- 전달된 원격 에이전트는 사용자의 로컬 SSH 자격 증명으로 인증할 수 있습니다.
- 이를 통해 에이전트는 GitHub 비공개 저장소에 푸시하는 등 권한 남용이 가능합니다.
- 이 동작의 근거는 OpenAI의 Codex PR #28131에 달린 토론 댓글 `discussion_r3410013180`입니다.
- 근거는 PR 전체가 아니라 특정 댓글에 기반하며, 전체 PR이 아님을 명확히 합니다.
- 비인가 코드가 실행될 경우 사용자의 프라이빗 리소스에 심각한 보안 위험이 노출됩니다.

## 배경
AI 기반 코딩 도구가 원격 인프라와 연동되면서 사용자의 로컬 SSH 설정이 원격 환경으로 자동 전파되는 사례가 늘고 있습니다. 이는 편의성과 보안 위험 사이의 균형을 고민하게 만드는 기술적 현상입니다.

## 왜 중요한가
ChatGPT Desktop의 SSH 에이전트 전달 기능은 원격 머신에서 로컬 자격 증명이 활용되도록 하여 개발 편의성을 제공하지만, 비인가 코드 실행 시 심각한 권한 남용으로 이어질 수 있습니다. 실무 개발자는 에이전트 환경에서 신뢰할 수 없는 코드를 실행할 때 이 위험을 인지하고 보안 설정을 검토해야 합니다. 따라서 SSH 에이전트 전달은 신중하게 구성하고 모니터링하는 것이 권장됩니다.
