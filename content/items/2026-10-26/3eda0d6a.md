---
title: 정부 기관 침투에 AI 에이전트 악용…PHP2Shell 취약점 공격 포착
date: '2026-10-26'
url: https://thehackernews.com/2026/10/php2shell-exploitation-hits-government.html
source: The Hacker News (AI 보안)
summary: 공격자들이 PHP2Shell 취약점을 통해 시스템에 침투한 뒤, 사후 공격 단계에서 자율 AI 에이전트 플랫폼을 활용한 정황이 정부
  기관 공격 사례에서 포착되었습니다. 취약점 탐색을 넘어 권한 상승과 내부 정찰 등 실전 공격 전 과정에 AI 에이전트가 본격 투입되는 추세를 보여줍니다.
  보안 팀은 AI 기반 자동화 침투 공격에 맞서 실시간 런타임 방어 체계를 강화해야 합니다.
tags:
- security
- agent
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzK2qokKedMIUzd876s0EWaLDb7qw-DMzlFWKvmfgCzMKZ2KVvdpZ-298SoEm1_PP6aoEBc6q1LAydnANGur1FbFNmXmhlo6zHtRFvgRcbx-LOoDoM_-JI-_7XkkM4r5q3LQH1SdfirarXTGeiu16d5YMDSeYs8tfJn5ITfRQ4DThbqkq66b4WdDQcOJqf/s1600/php2shell-exploit.jpg
---

## 핵심 내용
- 위협 행위자가 PHP2Shell 취약점(CVE-2026-109618, CVE-2026-109619)을 악용한 후 사후 공격 단계에서 자율 AI 에이전트 플랫폼을 사용한 정황이 포착됨
- 유럽 정부 기관 대상 공격에서 최초 침투 후 two hours 이내에 비밀번호 해시와 MFA 비밀에 접근했으며, Active Directory로 NTLM 릴레이 터널을 구축하고 도메인 관리자 권한 상승을 시도함(Unit 42)
- 공격 명령은 ==SHELLUSER==, ==PASSWD== 구분자로 감싸져 AI 모델이 읽을 수 있는 기계 해석 가능 출력을 생성함
- CYFIRMA는 21개 침해 노드에서 전 세계 PHP 인프라를 탐색하는 북한 연계 의심 캠페인을 발견했으며, 표적 호스트는 216개(미국, 일본, 한국, 태국, 인도네시아, 호주, 대만, 인도, 싱가포르, 아랍에미리트, 사우디아라비아, EU 등)
- 활동은 폐쇄 I2P 채널을 통해 조정되며, 라자루스 그룹 생태계와 연계된 한국어 사용자(전창혁 2, 최아린 등)로 중간 신뢰도 평가됨

## 주요 수치

| 항목 | 수치 | 출처 |
|---|---|---|
| 악용된 PHP2Shell 취약점 | CVE-2026-109618, CVE-2026-109619 | Unit 42 |
| 유럽 정부 기관 침투 후 비밀번호 해시·MFA 비밀 접근까지 걸린 시간 | two hours | Unit 42 |
| CYFIRMA 확인 침해 스캐닝 노드 수 | 21 | CYFIRMA |
| 표적 미패치 또는 부분 완화 호스트 수 | 216 | CYFIRMA |
| Bitsight 확인 PHP 관련 인터넷 노출 시스템 | nearly 37 million | Bitsight |
| Cloudflare 탐지 악용 시도 건수 | millions | Cloudflare |
| PHP Foundation 경고 세 번째 RCE 취약점 | CVE-2026-115560 | PHP Foundation |

## 배경
PHP2Shell은 기본 PHP 구성에서 원격 코드 실행이 가능한 치명적 취약점 두 개(CVE-2026-109618, CVE-2026-109619)로, 공격자가 공개 익스플로잇 이후 광범위한 스캐닝을 진행했다. PHP 재단은 세 번째 RCE 취약점(CVE-2026-115560)도 경고했으며, 이는 특정 세션 직렬화 핸들러 설정과 런타임 변경이 결합될 때만 발생한다.

## 왜 중요한가
공격자가 침투 후 단계에서 AI 에이전트를 활용해 정찰과 권한 상승을 자동화하고, 명령 출력을 AI가 읽기 쉬운 형태로 가공한다는 점이다. 개발자와 보안 팀은 PHP 런타임 자체를 업데이트하지 않으면 WAF나 플러그인 업데이트만으로는 근본적인 완화가 어렵다는 점을 인식하고 실시간 런타임 방어를 강화해야 한다.
