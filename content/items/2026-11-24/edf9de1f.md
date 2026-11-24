---
title: Z.ai, 첫 Loop Transformer 구조 적용한 플래그십 모델 'GLM-5.4' 공개
date: '2026-11-24'
url: https://news.hada.io/topic?id=37712&utm_source=geeknews&utm_medium=rss&utm_campaign=news
source: GeekNews
summary: Z.ai가 처음으로 Loop Transformer 구조를 적용한 플래그십 모델 'GLM-5.4'를 공개했다. 동일 레이어를 반복 실행하여
  파라미터를 크게 늘리지 않고도 계산 깊이를 확장하며 2T~3T 모델에 견줄 지능 수준을 목표로 한다.
tags:
- z.ai
- glm-5.4
- loop transformer
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-20b
image: https://social.news.hada.io/topic/37712/pde05dd4c931a7dccedc5afddefa01b9
---

## 핵심 내용
- GLM-5.4는 Z.ai가 처음으로 Loop Transformer 구조를 적용한 플래그십 모델이다.
- 같은 레이어를 반복 실행해 파라미터를 늘리지 않고 계산 깊이를 확장하며 750B 규모에서 2T~3T 모델에 견줄 지능 수준을 목표로 한다.
- 30B 통제 실험에서 반복형 모델은 총 학습 연산량을 약 10% 늘렸으나 수학·과학 추론, 긴 문맥 과제에서 큰 개선을 보였다.
- 게이트 기반 점진적 갱신과 하이브리드 KV 캐시, 희소 어텐션 인덱스 재사용 등 세 가지 구조 변경으로 배포 비용을 억제했다.
- GLM-5.4의 추론 속도는 비혼잡 시 최대 200토큰/초, 최대 부하 시 70~80토큰/초이며, 평균 출력 길이가 10~14% 감소했다.

## 주요 수치
| 항목 | 값 |
|---|---|
| 모델 규모 | 750B |
| 목표 지능 수준 | 2T~3T |
| 추가 학습 연산량 | 약 10% |
| 추론 속도 (비혼잡) | 200토큰/초 |
| 추론 속도 (최대 부하) | 70~80토큰/초 |
| 출력 길이 감소 | 10~14% |

## 배경
Loop Transformer는 2018년 Universal Transformer에서 제안된 가중치 공유 구조이며, 최근 연구에서 소규모 성능 개선이 보고되었다. Z.ai는 기존 사전학습 모델을 추가 학습으로 전환해 파라미터 효율을 높이고자 했다.

## 왜 중요한가
실무 개발자는 파라미터 수를 늘리지 않고 계산 깊이를 확장함으로써 모델 크기와 배포 비용을 동시에 관리할 수 있다. 반복 구조가 긴 추론 사슬이 필요한 과제에서 성능을 크게 끌어올리므로, 복잡한 문제 해결에 유용하다.
