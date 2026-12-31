---
title: AI의 수학적 발견 여파로 美 NIST·NSA, P-256 및 Ed25519 암호 알고리즘 폐지
date: '2027-01-01'
url: https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html
source: The Hacker News (AI 보안)
summary: 미국 국립표준기술연구소(NIST)와 NSA, CISA가 널리 사용되던 P-256과 Ed25519 디지털 서명 및 키 교환 알고리즘을
  전격 폐지하고 신규 사용을 금지했습니다. 이번 조치는 최근 프런티어 AI 모델들이 발표한 수학적 돌파구로 인해 기존 타원곡선 암호 체계의 안전성이
  급격히 위협받게 됨에 따라 단행되었습니다.
tags:
- cybersecurity
- cryptography
- nist
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgQbqt77OhwCGxuGimqJlbPN53vt-v2XsTxhqGXnD-Q8VLt0t56h8IKxSKkxucGI9prjoeYzuQR_8t_Hq4JPpihiyiHw9EYHum6yFeMTxHwKAAT44DcgY_CmY9vz-vlBxgzX1PInzRSIKEivj0yyTtczOT_kR3KenR1cFrxGuj6aC0bjGF8vSXSJ9UO2LE/s1600/nsa-2.jpg
---

## 핵심 내용
- 미국 NIST는 P-256 및 Ed25519를 포함한 384비트 미만의 모든 타원곡선 알고리즘을 즉시 폐지(deprecated)함.
- 2027년 12월 31일 이후에는 해당 소규모 곡선 알고리즘들의 신규 디지털 서명 및 신규 키 생성 용도 사용이 전면 금지됨.
- 이번 조치는 미국 프런티어 AI 랩들의 수학적 발견이 기존 타원곡선 암호 체계의 안전성을 위협할 위험이 있다고 판단했기 때문임.
- 기존에 서명된 데이터의 검증과 이미 보호된 정보의 키 재컴퓨팅은 레거시 용도로 계속 허용됨.
- NSA, CISA, NIST 등 5개 기관이 공동 성명을 발표하였으며, DSA, 디피-헬만 그룹(22, 23, 24), 타원곡선 페어링 기반 암호는 즉각적인 완화 조치가 필요하다고 명시함.

## 주요 수치

**암호 알고리즘 전환 일정표**

| 발효일 | 일정에 따른 상태 |
|---|---|
| 즉시 | P-256 및 Ed25519를 포함한 384비트 미만 곡선 폐지. FIPS 186 타입 파라미터를 사용하는 유한체 디피-헬만 및 MQV 사용 금지 |
| 2027년 12월 31일 이후 | 신규 서명 및 신규 키 확립을 위한 소규모 곡선 사용 금지. 보호된 정보의 서명 검증 및 키 재컴퓨팅은 레거시 용도로 지속 허용 |
| 2028년 12월 31일 이후 | RSA 및 P-384 이상의 곡선 폐지 |
| 2032년 12월 31일 이후 | 양자 취약 공개키 알고리즘의 일반적 사용 계획적 금지 |

## 배경
미국 정부는 프런티어 AI 랩들의 수학적 발견이 일부 전통적 공개키 암호화에 위험을 초래한다고 판단했다. NIST는 양자컴퓨터 관련 연구의 진전과 이러한 AI 발전 사항을 검토하여 기존 전환 일정을 앞당기기로 결정했다.

## 왜 중요한가
이번 조치는 최첨단 AI 기술이 이뤄낸 수학적 돌파구가 기존의 전 세계 디지털 보안 및 암호 체계에 실질적인 위협이 되기 시작했음을 보여주는 첫 공식 행정 조치다. 주요 보안 기관들이 암호화 전환 일정을 대폭 앞당김에 따라, 기업과 기관들은 차세대 포스트 양자 암호(PQC) 표준으로의 마이그레이션을 서둘러야 하는 상황이다.
