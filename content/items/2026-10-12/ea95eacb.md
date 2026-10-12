---
title: '로컬 AI 실전기: 맥 스튜디오에서 허메스·큐웬 돌리기'
date: '2026-10-12'
url: https://www.theverge.com/ai-artificial-intelligence/1008484/learning-local-ai-hermes-qwen-model-mac-studio-testing-diary-progress
source: The Verge AI
summary: 클라우드 의존 없이 맥 스튜디오에서 허메스, 큐웬 등 로컬 모델을 실무에 적용한 경험담을 공유한다. 모델 선택, 양자화, 컨텍스트
  길이, 툴체인 설정 등 실전 팁과 한계점을 솔직하게 다룬다. 온디바이스 AI 도입을 고민하는 개발자에게 구체적 참고자료가 된다.
tags:
- news
- local-llm
- deployment
by: crawler/openrouter/openrouter/free
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/10/100926_Asus_TUF_A14_Hermes_local_AI_ADiBenedetto_0001.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
---

## 핵심 내용
- M5 Ultra Mac Studio(256 GB 통합 메모리)에 Hermes Agent를 설치하고, 125 billion 파라미터·≈105 GB 크기의 Qwen 3.8 Flash Next 모델을 로컬에서 실행했다.
- Hermes를 이용해 매일 07:30 에 이메일·캘린더를 스캔해 간단한 브리핑을 제공하도록 cron 작업을 설정했으며, Steam API 키를 등록해 400개가 넘는 게임을 장르별로 자동 분류했다.
- 금융 기록 분석·노트북 사양 비교 스프레드시트 작성 등 민감 데이터를 클라우드 없이 로컬에서 처리했으며, 현재는 12개 정도의 벤치마크 테스트를 3회씩 반복하는 자동화 스크립트를 개발 중이다.
- 동일한 작업을 다른 하드웨어에서도 시험해 보기 위해 M6 Mac Mini, M5 MacBook Air, Asus TUF Gaming A14(AMD Strix Halo) 및 곧 출시될 RTX Spark(최대 128 GB RAM) 등을 언급했다.
- 로컬 모델은 토큰 비용이 들지 않아 큰 모델을 자유롭게 시도할 수 있지만, macOS가 슬립 상태이면 작업이 실패하거나 브리핑이 여러 차례 중단되는 등 여전히 안정성 문제가 존재한다.

## 주요 수치
**시스템 사양**
| 모델 | 통합 메모리 | 가격 |
|---|---|---|
| M5 Ultra Mac Studio | 256 GB | $12,000 |

**LLM 사양**
| 모델 | 파라미터 수 | 모델 크기 |
|---|---|---|
| Qwen 3.8 Flash Next | 125 billion | 105 GB |

**작업 수치**
| 작업 | 수치 |
|---|---|
| Steam 게임 수 | >400 |
| 일일 브리핑 실행 시간 | 07:30 am |
| 벤치마크 테스트 수 | ~12 |
| 테스트 반복 횟수 | 3 |

## 배경
개인 데이터가 클라우드에 노출되는 위험성을 우려하던 저자는 Apple이 로컬 AI에 최적화된 Mac 데스크톱을 강조하는 점을 계기로, 온‑디바이스 AI 환경을 직접 구축해 보기로 했다. 로컬 LLM은 토큰 비용이 없고, 민감 정보를 외부에 전송하지 않아 보안·프라이버시 측면에서 매력적인 대안으로 부각되고 있다.

## 왜 중요한가
실무 개발자는 클라우드 비용 절감과 데이터 유출 방지를 동시에 달성할 수 있다. 로컬에서 대규모 모델을 구동하면 토큰 과금 없이 복잡한 자동화 작업을 구현할 수 있어, 사내 워크플로우 효율성을 크게 높일 수 있다.
