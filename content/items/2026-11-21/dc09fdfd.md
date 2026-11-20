---
title: 해커들, 오픈소스 AI 침투 테스트 도구 'Cairn' 악용해 제로데이 취약점 발견
date: '2026-11-21'
url: https://www.bleepingcomputer.com/news/security/hackers-use-autonomous-ai-tool-cairn-to-find-zero-day-take-over-server/
source: BleepingComputer (AI 보안)
summary: 위협 행위자들이 오픈소스 AI 펜테스팅 프레임워크인 Cairn을 악용하여 의료 영상 응용 프로그램에서 이전에 알려지지 않은 취약점을
  찾아내고 서버를 장악하는 데 사용한 것으로 나타났습니다.
tags:
- aisecurity
- vulnerability
- pentesting
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://www.bleepstatic.com/content/hl-images/2022/05/12/evil-hacker-ai.jpg
---

## 핵심 내용
- 중국계로 추정되는 위협 행위자들이 오픈소스 AI 펜테스팅 프레임워크인 'Cairn'을 악용해 의료 영상 응용 프로그램의 제로데이 취약점을 발견하고 서버를 장악함.
- Amazon Threat Intelligence는 공격자들이 인증 없이 공개된 Cairn 인스턴스를 방치해 노출되면서 이 캠페인을 발견했다고 밝힘.
- 공격은 2026년 9월 8일에서 10일 사이에 주로 중국 외의 동아시아 교육 기관을 대상으로 감행됨.
- AI 에이전트는 MONAI Label에서 경로 순회(path traversal) 제로데이 취약점을 찾아 API 매핑부터 취약점 악용까지 11분 만에 수행함.
- 에이전트는 `sitecustomize.py` 파일에 파이썬 리버스 쉘을 작성하고 API 엔드포인트를 트리거하여 서버에 대한 루트 권한을 획득함.
- Amazon은 2026년 9월 8일부터 10일 사이에 관측된 캠페인 관련 IP 주소로 `142[.]4.98.145`와 `142[.]4.107.34`를 공유함.

## 주요 수치

**공격 시도 및 실패 사례**

| 작업 내용 | 소요 시간 / 시도 횟수 | 결과 |
| --- | --- | --- |
| Redis 서버 제어 시도 | 16시간, 148개 액션 | 실패 |
| 대학 GPU 서버 브루트포스 | 6시간, 30,000회 이상 자격 증명 조합 | 실패 |
| MONAI Label 제로데이 악용 | 11분 | 성공 |

## 배경
Cairn은 연구 및 방어 강화를 위해 여러 AI 에이전트를 사이버 작전에서 조정할 수 있도록 만든 합법적인 펜테스팅 도구이다. Gambit Security와 Google 등도 과거 대규모 신용카드 절도 작전이나 미국 항공우주 조직 공격에서 Cairn의 악용 사례를 보고한 바 있다.

## 왜 중요한가
AI 에이전트가 인간 보안팀이 대응하는 것보다 더 빠른 속도로 취약점을 찾아내고 악용할 수 있음을 보여준다. 실무 개발자와 보안 조직은 수동 조사에만 의존하지 않고 자동화된 방어 체계를 강화해야 한다.
