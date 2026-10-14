---
title: Visual Studio Copilot 원격 코드 실행 취약점 공개
date: '2026-10-15'
url: https://embracethered.com/blog/posts/2026/visual-studio-copilot-remote-code-execution/
source: Embrace The Red
summary: 마이크로소프트가 Visual Studio Copilot에서 중요한 원격 코드 실행 취약점(CVE-2026-103572)를 패치했으며,
  이 취약점은 중요도 높음으로 분류되었다.
tags:
- security
- vscode
- rce
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/openrouter/openrouter/free
image: https://embracethered.com/blog/images/2026/sqlcopilot/copilot-vs-rce.png
---

## 핵심 내용
- 마이크로소프트가 Visual Studio Copilot 및 SQL Server Management Studio(SSMS)에서 중요한 원격 코드 실행 취약점(CVE-2026-103572)을 패치했으며, 이 취약점은 '중요(Important)'로 분류되었습니다.
- 취약점의 근본 원인은 공유 DLL 파일 `Microsoft.VisualStudio.Copilot.Core.dll` 내의 파일 경로 검증 우회로, 공격자가 민감한 설정 파일(예: `.mcp.json`, `settings.VisualStudio.json`)을 수정할 수 있도록 합니다.
- 공격자는 파일명 끝에 `.`(마침표)를 추가하여 Windows의 정규화 동작을 악용해 경로 검증을 우회할 수 있습니다. 예를 들어 `.mcp.json.`는 실제로 `.mcp.json`로 저장되지만 검증 로직에서는 다른 문자열로 인식됩니다.
- 이 취약점은 Visual Studio 2022 및 2026, SSMS 등 모든 버전에 영향을 미치며, 공격자는 악성 MCP 서버를 추가하거나 `ripgrep` 경로를 악용하여 임의의 명령을 실행할 수 있습니다.
- 보고자는 2026년 8월 4일 취약점을 보고했고, 마이크로소프트는 2026년 10월 13일 패치를 배포했으나 보상은 $0으로 결정되었습니다.
- 패치는 `GetFullPath` 호출을 추가하여 파일명 정규화를 수행하며, 이를 통해 마침표 제거 및 상대 경로 해상도가 가능해집니다.

## 주요 수치

| 항목 | 값 |
|------|----|
| CVE ID | CVE-2026-103572 |
| 심각도 | Important |
| 취약 유형 | Remote Code Execution (RCE) |
| CVSS 점수 | 8.8 |
| 보고일 | 2026년 8월 4일 |
| 확인일 | 2026년 9월 16일 |
| 패치 배포일 | 2026년 10월 13일 (Patch Tuesday) |
| 보상 금액 | $0 |
| 영향 대상 | Visual Studio 2022, 2026, SSMS |
| 취약 DLL | Microsoft.VisualStudio.Copilot.Core.dll |

## 배경
이 취약점은 보고자가 SQL Copilot 보안 문제 수정을 검증하는 과정에서 MCP(MCP 서버 지원) 기능의 구현 방식을 조사하다 발견했습니다. 특히 Windows 파일 시스템의 정규화 동작과 Win32 계층 간의 차이로 인해 발생하는 보안 문제에 주목했습니다.

## 왜 중요한가
AI 에이전트 기반 개발 환경의 급속한 보급으로 인해 보안 모델 자체가 새롭게 도전받고 있습니다. 이 취약점은 AI 에이전트가 스스로 설정 파일을 수정할 수 있는 권한을 우회하는 것을 보여주며, 실무 개발자는 AI 도구의 보안 경계가 얼마나 취약할 수 있는지 인식해야 합니다. 또한, 마이크로소프트가 보안 패치를 제공하더라도 보상 체계가 미흡할 경우 장기적으로는 보안 연구자들의 참여가 줄어들 수 있다는 점에서도 주목할 만합니다.
