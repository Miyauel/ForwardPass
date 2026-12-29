---
title: 바이트댄스 오픈소스 AI 에이전트 'UI-TARS', 치명적 RCE 취약점 실제 악용 확인
date: '2026-12-30'
url: https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-rce-flaw-in-bytedance-ai-agent/
source: BleepingComputer (AI 보안)
summary: 바이트댄스의 오픈소스 AI 에이전트 프로젝트 UI-TARS에서 인증 없이 원격 명령을 실행할 수 있는 치명적인 취약점(CVE-2026-81735)이
  발견되어 실제 공격에 악용되고 있습니다. 자율 에이전트가 시스템 제어 권한을 가진 채 공격자에게 노출될 경우 치명적인 침해로 이어질 수 있어 즉각적인
  패치가 요구됩니다.
tags:
- aiagents
- vulnerability
- bytedance
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://www.bleepstatic.com/content/hl-images/2026/10/09/hacker-box.jpg
---

## 핵심 내용
- 바이트댄스의 오픈소스 AI 에이전트 프로젝트인 UI-TARS에서 인증 없이 원격 명령을 실행할 수 있는 치명적인 취약점(CVE-2026-81735)이 발견되어 실제 공격에 악용되고 있다.
- 해당 취약점은 Pluto Security 연구원들이 6월에 바이트댄스에 신고했으며, GitHub 소스 코드에는 수정되었으나 npm 패키지에는 반영되지 않았다.
- UI-TARS는 HTTP 모드로 실행될 때 MCP 서버가 모든 네트워크 인터페이스에서 수신 대기하는 문제를 가지고 있으며, 인증이 없어 임의의 쉘 명령 실행이 가능하다.
- 바이트댄스는 7월 1일에 소스 코드를 수정했으나, npm 패키지는 최신 버전인 1.2.4를 포함해 여전히 취약하며 프로젝트는 11월 9일에 아카이브되었다.
- VulnCheck는 12월 26일 카나리 네트워크를 대상으로 한 공격 시도를 감지한 후 CVE-2026-81735를 KEV 카탈로그에 추가했다.
- Pluto Security는 호스트 헤더 검증 부재로 인해 악성 웹페이지가 명령을 실행할 수 있는 두 번째 보안 문제(GHSA-h392-jwjc-v348)도 보고했으나, 이 결함은 12월 28일 기준 수정되지 않았다.

## 주요 수치
| 항목 | 내용 |
| :--- | :--- |
| 치명적 취약점 ID | CVE-2026-81735 |
| 두 번째 보안 문제 ID | GHSA-h392-jwjc-v348 |
| GitHub 인기 지표 | 40,000개 이상의 스타, 4,000개 이상의 포크 |
| 취약한 npm 패키지 버전 | 1.2.4 |
| 바이트댄스의 소스 코드 수정일 | 2026년 7월 1일 |
| 프로젝트 아카이브일 | 2026년 11월 9일 |
| VulnCheck KEV 추가일 | 2026년 12월 26일 |

## 배경
UI-TARS는 그래픽 사용자 인터페이스(GUI)를 통해 컴퓨터를 자율적으로 조작하도록 설계된 바이트댄스의 오픈소스 AI 에이전트 프로젝트이다. 해당 프로젝트의 MCP 서버가 HTTP 모드로 실행될 때 기본적으로 로컬호스트에 바인딩된다는 문서 내용과 달리 모든 네트워크 인터페이스에서 수신 대기하면서 취약점이 노출되었다.

## 왜 중요한가
시스템 제어 권한을 가진 자율 AI 에이전트가 인증 없이 원격 공격에 노출될 경우, 기업 인프라와 개발자 환경 전체가 치명적인 침해를 입을 수 있다. 특히 패치가 공식 npm 패키지에 배포되지 않고 소스 코드에만 머물러 있어 사용자들의 즉각적인 주의와 대응이 필요하다.
