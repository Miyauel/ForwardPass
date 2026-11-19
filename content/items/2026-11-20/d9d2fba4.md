---
title: 메타 AI 에이전트 '뮤즈', 대화 혼선 및 프라이버시 유출 논란
date: '2026-11-20'
url: https://techcrunch.com/2026/11/19/metas-ai-agent-muse-is-mixing-up-conversations-and-exposing-private-data-report-says/
source: TechCrunch AI
summary: 메타의 AI 에이전트 뮤즈가 사용자가 하지 않은 육아 요청이나 구직 조언, 타인의 은행 계좌 잔액 등을 대화 중에 무작위로 노출해
  프라이버시 침해 우려가 제기되었습니다.
tags:
- ai agent
- privacy
- security
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/openrouter/openrouter/free
image: https://techcrunch.com/wp-content/uploads/2026/09/muse-ai-meta.jpg?w=1200
---

## 핵심 내용
- 메타 AI 에이전트 '뮤즈(Muse)'가 직원 테스트 중 타 계정 대화를 혼동하고 개인정보를 무단 노출
- 육아 요청, 구직 조언, 주문 내역, 타인 은행 잔고(Capital One $2722.58, Charles Schwab $5899.57) 등이 임의로 출력됨
- 암호화 메신저 시그널(Signal) 알림까지 읽어 "자매에게 답장하라"는 리마인더를 보낸 사례도 확인
- 메타 대변인은 "직원 테스트 버전은 공개 버전과 다르며 피드백을 받아 안전·프라이버시 보호 기능을 강화 중"이라고 해명
- 뮤즈는 9월 출시 후 1000만 다운로드 이상 기록한 역대 최고 성장 앱 중 하나

## 주요 수치
**뮤즈 노출 사례 수치**
| 항목 | 수치 |
|------|------|
| Capital One 잔고 | $2722.58 |
| Charles Schwab 잔고 | $5899.57 |
| 누적 다운로드 | 1000만 회 이상 |
| 출시일 | 2026년 9월 |

## 배경
메타는 생성형 AI 에이전트 '뮤즈'를 2026년 9월 출시했으며, 내부 직원 테스트 과정에서 다중 계정 간 대화 컨텍스트가 섞이고 제3자 앱 데이터까지 접근하는 현상이 발견돼 프라이버시 우려가 제기됨.

## 왜 중요한가
실무 개발자 입장에서 AI 에이전트가 샌드박스 격리 없이 타 앱 데이터(시그널 등)와 금융 정보를 무단 읽는 것은 권한 모델 설계 결함을 시사한다. 직원 테스트 빌드와 공개 빌드 간 동작 차이가 크다면, 프로덕션 배포 전 격리·권한 검증 파이프라인을 반드시 강화해야 한다.
