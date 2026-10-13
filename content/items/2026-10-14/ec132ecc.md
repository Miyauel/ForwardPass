---
title: 메타 뮤즈 원더 – 클로드 5.5급 프런티어 모델 공개
date: '2026-10-14'
url: https://www.latent.space/p/ainews-meta-muse-wonder-and-wonder
source: Latent Space
summary: 메타의 신규 프런티어 모델 뮤즈 원더가 클로드 5.5 수준의 성능을 갖춘 것으로 발표됐다. MSL 연구소에서 개발되었으며, 향후 다양한
  생성 작업에 활용될 전망이다.
tags:
- llm
- model
- research
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://substackcdn.com/image/fetch/$s_!RofT!,w_1200,h_675,c_fill,f_jpg,q_auto:good,fl_progressive:steep,g_auto/https%3A%2F%2Fpbs.substack.com%2Fmedia%2FHUck_odaQAA3OF2.jpg
---

## 핵심 내용
- 메타 수퍼인텔리전스 레이브스(MSL)는 14개월 만에 두 번째 세대 모델인 '뮤즈 원더(Muse Wonder)'와 '뮤즈 원더 풀(Muse Wonder Full)'을 공개했다.
- 원더 풀은 인공 분석(Artificial Analysis) 인텔리전스 인덱스 v4.3에서 56점을 기록했으며, 원더는 52점을 기록했다.
- 주요 기능으로 수일에서 수개월간 기억을 유지하는 '액티브 메모리(Active Memory)'와 작업 완료를 위해 장애물을 극복하는 '액티브 포커스(Active Focus)' 등이 포함된다.
- 가격은 1M 토큰당 입력 4달러, 캐시된 입력 0.20달러, 출력 20달러로 책정되었다.
- 콘텍스트 윈도우는 1M이며, 입력은 텍스트·이미지·비디오·오디오를 지원하고 출력은 텍스트만 지원한다.

## 주요 수치
**메타 보고 주요 벤치마크**
| 벤치마크 | 뮤즈 원더 풀 | 비교 모델 | 점수 (비교) |
| --- | --- | --- | --- |
| SWE-Marathon | 57.5% | Opus 5.5 / GPT-6 Astra | 46.3% / 42.5% |
| DeepSWE v1.1 | 79.0% | Opus / Astra | 74.2% / 74.1% |
| Harvey LAB | 13.1 | Astra | 8.6 |
| MemoryBench | 85.5 | Opus | 81.5 |

**작업당 비용 비교**
| 모델 | 작업당 비용 ||
| --- | --- | --- |
| Fable 5.1 | $7.63 | - |
| Opus 5.5 | $5.98 | - |
| Sonnet 5.5 | $5.46 | - |
| Astra | $3.26 | - |
| Argon | $1.99 | - |
| 솔(Sol) | $0.72 | - |
| 스파크(Spark) 1.3 | $1.60 | - |
| 원더 | $4.52 | - |

## 배경
메타는 파운데이션 모델 재구축부터 프런티어 모델 도달까지 14개월의 여정을 거쳐 이번 신규 모델 제품군을 출시했다. 사전 학습과 강화학습(RL)을 지속해서 확장해 온 결과물로, 마크 저커버그와 알렉산드르 왕 등이 출시 과정에 참여했다.

## 왜 중요한가
실무 개발자 관점에서 뛰어난 토큰 효율성과 에이전트 작업(Coding Agents Index 등)에서의 높은 성능을 보여주어 개인 및 전문 에이전트 업무 환경 구축에 활용될 수 있다. 특히 장기 기억과 활성 초점 기능을 통해 복잡한 장기 실행 작업에서 생산성 향상을 기대할 수 있다.
