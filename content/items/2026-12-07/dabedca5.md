---
title: 오픈소스 허니팟 'ArtexPot', 취약점 악용해 공격자 환경 역해킹
date: '2026-12-07'
url: https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/
source: BleepingComputer (AI 보안)
summary: 공개형 침투 테스트 AI 프레임워크의 취약점을 역이용해 공격자의 시스템을 직접 침해하는 허니팟 아키텍처가 등장했습니다. AI 보안
  공방이 고도화되고 있음을 보여줍니다.
tags:
- security
- honeypot
- penetration testing
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://www.bleepstatic.com/content/hl-images/2026/12/06/artexpot.jpg
---

## 핵심 내용
- 오픈소스 허니팟 시스템인 ArtexPot이 공개형 AI 침투 테스트 프레임워크인 ARTEX의 취약점을 역이용해 공격자의 시스템을 직접 침해하는 '해킹 백(hack back)' 기능을 선보였다.
- 사이버보안 기업 NebuSec 연구원들은 ARTEX v0.3.15 버전의 취약점을 이용해 평균 3분 미만(가장 빠른 공격은 27초) 만에 원격 코드 실행(RCE)을 달성했다.
- ARTEX는 7월에 출시된 AI 기반 보안 침투 테스트 도구로, 10월부터 중국 관련 해커 그룹을 포함한 사이버 범죄자들에 의해 금융, 정부, 통신 등 200곳 이상의 조직을 공격하는 데 악용되었다.
- ArtexPot은 ARTEX의 설계 약점 3가지를 활용하며, DeepSeek의 *deepseek-flash-cyber*와 OpenAI의 *gpt-5.6-sol* 모델을 구동 환경으로 한 테스트에서 36회 중 33회 성공했다.
- NebuSec은 ArtexPot이 무단 해킹의 법적 문제를 피하기 위해 영구적인 접근을 유지하지 않고 연결을 끊기 전에 기본 정보만 수집하도록 설계했다고 밝혔다.

## 주요 수치

**ArtexPot 테스트 및 성능 결과**

| 항목 | 내용 | 수치 ||
|---|---|---|---|
| 대상 ARTEX 버전 | ARTEX 버전 | 0.3.15 |
| 테스트 총 횟수 | NebuSec의 초기 테스트 | 36회 |
| 성공 횟수 | 전체 성공 횟수 | 33회 |
| DeepSeek 모델 테스트 | *deepseek-flash-cyber* 모델 테스트 | 18회 중 18회 성공 |
| OpenAI 모델 테스트 | *gpt-5.6-sol* 모델 테스트 | 18회 중 15회 성공 |
| 평균 침해 소요 시간 | 원격 코드 실행 평균 시간 | 평균 3분 미만 |
| 최단 침해 소요 시간 | 가장 빠른 공격 (git-dumper 제로데이 활용) | 27초 |
| 페이로드 로더 크기 | 각 트랩이 전달하는 로더 크기 | 약 4.4 KB |

## 배경
공개형 AI 침투 테스트 프레임워크 ARTEX는 정찰부터 취약점 발견, 데이터 유출까지 공격 단계를 자동화하는 도구로 7월에 출시되었다. 이 도구가 중국 관련 해커들을 비롯한 여러 위협 행위자들에 의해 광범위하게 악용되면서, FBI는 11월 중순에 이를 경고하고 방어자들이 머신 스피드 공격에 대응하기 위해 사고 대응 과정에 AI 자동화를 도입할 것을 촉구했다.

## 왜 중요한가
이번 사건은 AI 기반 공격 도구가 사이버 범죄에 널리 악용되는 상황에서, 방어자들도 AI의 취약점을 역이용하는 고도화된 허니팟 아키텍처로 반격에 나설 수 있음을 보여준다. 다만 무단 해킹의 법적 문제와 보안 설계의 허점에 대한 경각심을 동시에 높이고 있다.
