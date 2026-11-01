---
title: Memdoor, 소형 모델 5개 협업으로 고난도 코딩 벤치마크 돌파
date: '2026-11-02'
url: https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve
source: Hacker News
summary: Qwen 27B 모델 5개를 팀 단위로 구성한 Memdoor 워크플로가 LiveCodeBench Hard 벤치마크에서 대형 프런티어
  모델을 능가하는 성과를 냈습니다. 단일 초거대 모델에 의존하지 않고도 구조화된 다중 에이전트 협업과 메모리 하네스로 복잡한 코딩 문제를 풀 수
  있음을 보여줍니다.
tags:
- agent
- open-source
- coding
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/b0abdc0969555ab90c316b4fdf41dd47b744e17d57bc332dae8cf58ba67ff9f4/guregodevo/memdoor
---

## 핵심 내용
- Qwen 27B 모델 5개를 팀 단위로 구성한 Memdoor 워크플로가 LiveCodeBench Hard 벤치마크에서 성과를 냈다.
- GVS5H(Lee, 2026) 방법론을 기반으로 한 Memdoor 워크플로는 8개의 YAML 파일로 구성되며 코드가 없고 모델 이름이 지정되어 있지 않다.
- 각 모델은 신선한 컨텍스트에서 시작하며 디스크상의 파일을 통해서만 소통하고, 모델이 아닌 샘플을 실행하는 스크립트가 성공 여부를 결정한다.
- LiveCodeBench Hard 리스트의 첫 10개 문제에 대해 5패스씩 테스트한 결과, 평균 점수 9.8점을 기록했다.
- OpenRouter를 통해 모델이 실행되었으며, 50번의 실행에 중간값으로 문제당 40분과 0.39달러가 소요되어 총 35.79달러의 비용이 들었다.

## 주요 수치

**LiveCodeBench Hard 10문제 5패스 결과 비교**

| 패스 | 이번 워크플로 | 저자 하네스 | Fable 5, 단일 호출 |
|---|---|---|---|
| 1 | **10** / 10 | 9 | 7 |
| 2 | **10** / 10 | 10 | 8 |
| 3 | **10** / 10 | 10 | 10 |
| 4 | **10** / 10 | 9 | 8 |
| 5 | **9** / 10 | 10 | 7 |
| 평균 | **9.8** | 9.6 | 8.0 |

**워크플로 단계별 역할 및 입출력**

| 단계 | 종류 | 읽기 | 쓰기 |
|---|---|---|---|
| `plan` | 에이전트 | `task.md` | `plan.md`, `notes.md` |
| `ideate-a`, `ideate-b` | 에이전트, 병렬 | 계획 | 각 제안: 가장 직접적인 증명 가능 알고리즘, 다른 계열의 알고리즘 하나 |
| `solve` | 에이전트 | 두 제안 모두 | `solution.py`, `notes.md`의 결정 사항 |
| `test` | 명령어 | `tests/` | `test-output.log` (실행 실패 유발 안 함) |
| `review` | 에이전트 | 테스트 출력 | `notes.md`의 수정 지침 |
| `repair` | 에이전트 | 지침 | 수정된 `solution.py` 또는 없음 |
| `verify` | 명령어 | `tests/` | 판정: 0이 아닌 종료 코드는 실행 실패 처리 |

## 왜 중요한가
실무 개발자는 단일 초거대 모델에만 의존하지 않고, 구조화된 다중 에이전트 협업과 파일 기반의 메모리 하네스를 활용하여 복잡한 코딩 문제를 해결하는 대안적 워크플로를 구축할 수 있다. 모델 자체를 고정하지 않고 YAML 설정과 프롬프트 조율만으로 로컬 및 원격 모델을 유연하게 교체하며 테스트 자동화를 수행할 수 있다.
