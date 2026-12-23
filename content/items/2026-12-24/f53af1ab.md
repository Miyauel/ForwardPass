---
title: 공격자, AI 도구 악용해 게임 및 소프트웨어 다운로드 사이트 해킹 후 멀웨어 유포
date: '2026-12-24'
url: https://thehackernews.com/2026/12/attacker-uses-ai-to-hijack-five-gaming.html
source: The Hacker News (AI 보안)
summary: 러시아어권 해커가 AI 기반 침투 테스트 도구를 악용해 5개의 게임 및 소프트웨어 다운로드 사이트를 컴프로마이즈하고 윈도우 악성코드를
  유포한 사실이 보안 연구원들에 의해 밝혀졌다. AI 기술이 공격자들의 자동화된 침투 및 확산 무기로 활용되고 있음을 보여준다.
tags:
- ai security
- malware
- penetration testing
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDiZsi-6HASuhGFt5o8BnlcRpMvfdrK6PAMpHXtPIne4u4J8WcWL_LpT9OtywMPqYwCd1vQEzxsr9bxJLBNbRhFct_UWmaFiBJCflqLheNLK2fqMROoHXpEZ4h_I7ejHZSaJ7mGCJ8LCSGRfWWmNpwTtHmz8RsTB8mrTn3KS4rSgTeng5bxkNA54paWj7O/s1600/zips.jpg
---

## 핵심 내용
- 러시아어권 공격자가 AI 기반 침투 테스트 도구인 PentestCode를 악용해 게임 및 소프트웨어 다운로드 사이트 5곳을 컴프로마이즈하였다.
- 피해를 입은 사이트는 Vimm's Lair, MyRealGames, Ziperto, Windows10Download, ETS2World이며 총 36개 도메인이 타겟팅되었다.
- 공격자는 정삭적인 다운로드 링크를 원격 액세스 봇을 설치하는 윈도우 실행 파일(Installer-setup.exe 등)로 교체하였다.
- 공격자의 인프라에서 AI 에이전트 활동 로그, 작업 기록, 공격 스크립트, 멀웨어 아티팩트 등 3,060개 이상의 파일이 공개 상태로 발견되어 이번 캠페인이 드러났다.
- 멀웨어는 Microsoft Defender 예외 설정, 안티바이러스 제품 확인, 권한 상승 및 가상 머신 탐지 우회 기능을 갖추고 있다.
- SoftDeluxe와 MemuPlay 사이트에서는 SQL 인젝션 등을 통해 사용자 계정 및 관리자 비밀번호 해시가 유출되었다.

## 주요 수치
**피해 사이트 및 변경 내역**

| 사이트 이름 | 활용된 취약점 또는 방식 | 영향 범위 | 페이로드 / 결과 |
| --- | --- | --- | --- |
| Vimm's Lair | SQL 인젝션, 7-Zip 옵션 인젝션 | 59개 게임 아카이브, 129,444개 게임 페이지 | 다운로드 링크 교체 및 페이로드 삽입 |
| MyRealGames | 관리자 백엔드 권한 우회, PHP 웹 쉘 | 1,424개 페이지 (474개 버튼, 508개 실행 파일) | 다운로드 링크 및 실행 파일 교체 |
| Ziperto | WP Rocket 코드 실행 취약점 (CVE-2026-125812, CVSS 9.8) | 18,792개 포스트 | 다운로드 링크 교체 |
| Windows10Download | 인증 없는 PAD 파일 수락 기능 악용 | 13,442개 소프트웨어 리스팅 | 페이로드 링크로 업데이트 표시 |
| ETS2World | WP Rocket 캐시를 통한 저장형 콘텐츠 인젝션 | 89,651개 포스트 (데스크톱 32,263개, 모바일 69,574개 페이지) | 다운로드 링크 교체 |
| SoftDeluxe | SQL 인젝션, 취약한 관리자 비밀번호 | 275개 사용자 계정 및 비밀번호 해시, 7,249개 액세스 기록 | 직원 휴가 시스템 관리자 권한 획득 |
| MemuPlay | Page View Count WordPress 플러그인 SQL 인젝션 (CVE-2022-0434, CVSS 9.8) | 2개의 관리자 비밀번호 해시, 6,933명 사용자 테이블 | 데이터베이스 정보 유출 |

## 왜 중요한가
이번 사건은 공격자들이 AI 기반 침투 테스트 프레임워크와 에이전트를 활용해 대규모 웹사이트 해킹과 멀웨어 유포를 자동화하고 있음을 보여준다. 신뢰받는 소프트웨어 다운로드 소스가 공격당할 경우 일반 사용자가 무방비하게 멀웨어에 노출될 수 있어, AI 시대의 새로운 보안 위협에 대한 경각심을 높인다.
