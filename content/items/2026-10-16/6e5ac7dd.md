---
title: 안드로이드, 메시지 스캠 및 가짜 전화 방지 AI 방어 기능 출시
date: '2026-10-16'
url: https://www.bleepingcomputer.com/news/security/android-gets-ai-defenses-against-messaging-scams-fake-calls/
source: BleepingComputer (AI 보안)
summary: 구글이 안드로이드에 스캠 메시지와 통화 forwarding 남용을 탐지하는 AI 기반 방어 기능을 발표했으며 현재 대상 기기에 점진적으로
  배포 중이다.
tags:
- security
- android
- ai-defense
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://www.bleepstatic.com/content/hl-images/2026/10/15/android.jpg
---

## 핵심 내용
- 구글이 안드로이드 기기를 대상으로 스캠 메시지와 통화 forwarding 남용을 탐지하는 새로운 AI 기반 방어 기능을 발표하고 점진적 배포를 시작했다.
- Google Messages의 새로운 보호 기능은 클라우드 기반 Gemini 분석을 활용하여 미지의 발신자와의 대화를 암호화된 Private AI Compute 환경에서 분석한다.
- 기기 내 Gemini Nano 모델을 통해 실시간 웹 신호로 낯선 링크를 검사하며, 저장되지 않은 번호의 링크를 열기 전 경고를 제공한다.
- 안드로이드 시스템 전반에서 채팅 알림 내 스캠 탐지 확대, 화면 공유 시 민감 정보 마스킹, 통화 포워딩 무단 활성화 차단 등이 적용된다.
- 금융 기관 사칭을 막기 위한 검증된 은행 전화 시스템이 확장되어, 발신 번호 스푸핑 시도가 탐지되면 통화가 자동으로 종료된다.

## 배경
모바일 사기는 단순한 로보콜과 피싱 문자를 넘어 발신 번호 변조, 가짜 은행 알림, AI 음성 복제 등을 활용하는 고도화된 형태로 진화했다. 이로 인해 사용자가 모든 위험 신호를 직접 포착하는 것이 거의 불가능해짐에 따라 구글이 새로운 AI 방어 체계를 도입했다.

## 왜 중요한가
지능화된 AI 기반 모바일 사기와 피싱 공격이 증가하는 상황에서, 온디바이스 및 클라우드 AI를 결합한 실시간 탐지 기능은 사용자의 민감한 개인정보와 자산을 보호하는 데 필수적이다. 실무 개발자와 보안 담당자는 늘어나는 AI 속도의 공격에 대응하기 위해 강화된 안드로이드의 보안 레이어와 방어 메커니즘을 숙지할 필요가 있다.
