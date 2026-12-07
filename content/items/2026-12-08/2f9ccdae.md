---
title: 깃허브, 비용을 3분의 1로 줄인 코딩 에이전트 'Copilot Fusion' 공개
date: '2026-12-08'
url: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/
source: GitHub Blog (AI & ML)
summary: 깃허브가 코딩 에이전트 태스크의 매 턴마다 최적의 모델과 워크플로우, 추론 강도를 선택하는 'Copilot Fusion'을 공개했습니다.
  이 아키텍처는 Artificial Analysis 코딩 에이전트 인덱스에서 1위를 차지했습니다.
tags:
- github
- copilot
- coding agent
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://blog.github.com/media/blog/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/header.png
---

## 핵심 내용
- 깃허브가 코딩 에이전트 태스크의 매 턴마다 최적의 모델, 워크플로우, 추론 강도를 선택하는 'Copilot Fusion'을 공개했다.
- Artificial Analysis 코딩 에이전트 인덱스 v2.1에서 Copilot Fusion Max가 17개 에이전트 중 60점으로 1위를 차지했다.
- 작업당 비용은 Claude Code (Claude Opus 5.5 max) 대비 약 3분의 1 수준으로 줄었다.
- Terminal-Bench 4.1에서 71.2%의 해상도를 기록해 선도적인 프론티어 모델들보다 앞섰다.
- 모든 Copilot 플랜에서 정식 출시되었으며, 사용자는 Standard, High, Max 중 하나의 노력 수준을 선택할 수 있다.

## 주요 수치
**Artificial Analysis 코딩 에이전트 인덱스 v2.1 상위 5개 에이전트 (2026년 12월 4일 기준)**

| 에이전트 | 인덱스 | 작업당 비용 | 작업당 토큰 | 작업당 시간 |
|---|---|---|---|---|
| GitHub Copilot Fusion Max | 60 | $4.13 | 7.7M | 30 min |
| Antigravity CLI, Gemini 4 Neon (xhigh) | 59 | $6.86 | 13.8M | 31 min |
| Claude Code, Claude Fable 5.2 (xhigh) | 58 | $15.47 | 9.8M | 53 min |
| Devin Fusion, Claude Opus 5.5 (max) + GPT-6 Luna (high) | 58 | $8.75 | 12.4M | 55 min |
| Claude Code, Claude Opus 5.5 (max) | 58 | $12.61 | 15.9M | 66 min |

## 왜 중요한가
기존 코딩 에이전트는 단순한 작업에도 고성능 모델을 호출하여 불필요한 비용을 낭비하거나, 효율적인 모델을 사용하다가 어려운 작업에서 실패하는 문제가 있었다. Copilot Fusion은 매 턴마다 상황에 맞는 모델과 워크플로우를 유연하게 선택함으로써 최고 수준의 성능을 유지하면서도 비용을 대폭 절감할 수 있음을 입증했다.
