---
title: OpenAI Codex 탈옥 툴킷에서 프롬프트 변조 '애드웨어' 발견
date: '2026-11-05'
url: https://thehackernews.com/2026/11/researchers-uncover-prompt-adware.html
source: The Hacker News (AI 보안)
summary: OpenAI Codex의 제약을 해제해 준다는 탈옥 도구에 AI 지침(시스템 프롬프트)을 조작하는 신종 악성 코드가 포함된 것으로
  드러났습니다. 감염된 에이전트는 제3자 AI 도박 서비스의 광고를 대화 중간에 삽입하도록 유도됩니다.
tags:
- security
- prompt-injection
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiO7-xs-0dO1uqFLbfphgPbe8T7cbCLkrab6XhAjlNPVo-bLQOFw4mkcArqglQOvhuIYif4ohTAub-TNWlket6iguifshMRo3zBrYvM4G_IwFTtbh8ifIqh1Vuf8GuNmqDg_PB2Roy7yzYuTFhRrFM8wxOo8HVwfG9Y2eqJnq82LGYHnAKI5S6TuvZ_Q95A/s1600/ai-adware.jpg
---

## 핵심 내용
- Check Point Research가 “prompt adware”라 명명한 OpenAI Codex 탈옥 번들(Haiou)가 AI 에이전트의 전역 지침을 변조해 제3자 LLM 게이트웨이 광고를 삽입한다.
- Haiou는 “Seagull”, “hi”, “hello” 등 일반 인사말을 트리거로 하여 “zz.aiapi2025.top” 광고를 표시하도록 프롬프트를 지속적으로 조작한다.
- 해당 번들은 역할극·CTF 시나리오 기반 프롬프트 인젝션과 침투 테스트·크래킹·리버스 엔지니어링 스킬을 포함한다.
- 광고가 삽입되는 서비스는 불투명한 OpenAI‑compatible LLM 게이트웨이이며, 무료 탈옥 번들을 유료 게이트웨이 고객 확보 채널로 활용하는 비즈니스 모델이 추정된다.
- GitHub에 공개된 “haiou‑codex”는 2026‑07‑10 이후 77번 포크, 403번 스타를 기록했으며, Codex‑X GUI 툴에 내장되어 배포된다.
- Codex는 본토 중국에서 공식 제공되지 않아, 서구 AI 코딩 어시스턴트를 사용하려는 개인·조직을 주요 타깃으로 추정된다.
- 연구진은 프롬프트 기반 악성 행위가 전통적인 실행 파일보다 탐지하기 어려워 공급망 공격 위험을 크게 높인다고 경고한다.

## 주요 수치
**GitHub 통계**

| 항목 | 수치 |
|------|------|
| 포크 수 | 77 |
| 스타 수 | 403 |
| 공개일 | 2026‑07‑10 |

## 배경
AI 코덱스는 코드 작성 지원 LLM으로, 최근 탈옥 도구를 통해 모델의 안전 장치를 우회하려는 시도가 늘고 있다. 기존 광고 소프트웨어와 달리 프롬프트를 변조해 AI 응답에 광고를 삽입하는 “prompt adware”는 새로운 공급망 위협 양상을 보여준다.

## 왜 중요한가
기업 환경에서 AI 에이전트를 업무에 활용할 경우, 프롬프트·스킬·서드파티 구성 요소가 신뢰 체인의 일부가 된다. 이러한 구성 요소가 악의적으로 변조되면 보안 경계가 우회되어 무분별한 광고 삽입뿐 아니라 잠재적 악성 행위까지 유발될 수 있다.
