---
title: 딥시크, 신규 오픈 모델 'DeepSeek-V4.1-Flash-1214' 공개
date: '2026-12-15'
url: https://api-docs.deepseek.com/zh-cn/updates/
source: Hacker News
summary: 해커스 상위권 및 허깅페이스 트렌딩에서 큰 주목을 받은 딥시크의 신규 모델 'DeepSeek-V4.1-Flash-1214'가 공개되었습니다.
tags:
- deepseek
- open model
- llm
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://api-docs.deepseek.com/zh-cn/img/deepseek-social-card.jpeg
---

## 핵심 내용
- 딥시크는 2026년 12월 14일 신규 오픈 모델 'DeepSeek-V4.1-Flash-1214'를 공개했으며, 官方 웹페이지, 앱, API에 적용했다.
- 신규 모델은 엔비디아 GPU와 어센드(昇腾) 950DT를 联合 훈련하여 제작되었으며, API 호출 방식과 가격은 `deepseek-flash`로 유지된다.
- Terminal Bench 4.1, Terminal Bench Science 0.1, SWE-sweep, OSWorld V2.1, THU-ResearchMath 등 각 基准 测试에서 성능이 향상되었다.
- 병렬 工具 调用을 활용해 대기 횟수와 시간을 줄이고, 단 대단 任务 耗时를 대폭 단축했다.
- 장기 복잡 Task를 수행하는 자동 컴퓨터 操作(Computer Use) 능력과 제로 베이스 프로젝트 构建 및 자기 改进 능력이 강화되었다.

## 주요 수치

**DeepSeek-V4.1-Flash-1214 성능**

| 벤치마크 | 점수 |
|---|---|
| Terminal Bench 4.1 | 61.1 |
| Terminal Bench Science 0.1 | 46.5 |
| SWE-sweep | 13.1 |
| OSWorld V2.1 | 83.3 |
| THU-ResearchMath | 65.7 |

## 배경
딥시크는 지속적인 후훈련 및 모델 구조 개선을 통해 V4.1-Flash 시리즈를 꾸준히 업데이트해 왔다. 이번 12월 14일 업데이트는 이전 버전인 V4.1-Flash-1017에 이은 최신 반복 버전이다.

## 왜 중요한가
이번 업데이트는 벤치마크 점수 향상뿐만 아니라 병렬 도구 호출을 통한 속도 개선과 자율적인 컴퓨터 제어 능력을 강화하여 실제 에이전트 작업의 효율을 높인다. 개발자들은 기존 API 설정을 유지하면서 향상된 성능과 긴밀한 긴밀한 컴퓨터 오퍼레이션 기능을 활용할 수 있다.
