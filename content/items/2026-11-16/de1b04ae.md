---
title: '"AI가 생성한 코드는 모두 오픈소스로 공개되어야 한다" 논쟁'
date: '2026-11-16'
url: https://jakub.jankiewicz.org/blog/ai-code-open-source/
source: Hacker News
summary: AI 모델이 오픈소스 생태계의 데이터를 학습해 구축된 만큼 순수 AI가 작성한 코드는 모두 오픈소스로 공개되어야 한다는 주장이 개발자
  커뮤니티에서 큰 화제를 모았습니다. 작성자는 오픈소스 지식을 비공개 독점 코드로 전환하는 관행을 라이선스 세탁에 비유하며 비인간 창작물의 저작권
  불인정 원칙을 강조했습니다. 에이전트 코딩 보편화에 따른 저작권과 오픈소스 라이선스 해석에 대해 활발한 토론이 이어지고 있습니다.
tags:
- llm
- open-source
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://jakub.jankiewicz.org/img/en/ai-code-open-source.png
---

## 핵심 내용
- AI 모델은 RMS가 GNU Project와 Free Software Movement를 선언한 이후 공개된 방대한 오픈소스 코드를 무단으로 수집·학습했다.
- 모델 학습에 Stack Overflow와 Stack Exchange 등 Creative Commons 라이선스가 적용된 사이트의 데이터도 포함돼 있다.
- 비인간이 만든 순수 AI 코드는 저작권이 인정되지 않으며, 미국 판례인 Monkey Selfie 사건을 근거로 공개 도메인으로 처리돼야 한다.
- 영국 등 일부 국가에서는 컴퓨터 생성물에 제한적 저작권을 부여하지만, 공정성을 위해 CC0 혹은 오픈소스 라이선스로 공개할 것을 주장한다.
- 개발자는 프롬프트 작성 외에 거의 검토 없이 AI가 만든 코드를 사용하고 있으며, 이러한 코드도 오픈소스로 공개돼야 한다.

## 배경
AI 모델은 인터넷에 공개된 수많은 오픈소스 프로젝트와 Stack Overflow·Stack Exchange와 같은 Q&A 사이트의 코드를 학습 데이터로 활용한다. 이러한 데이터는 원저작자에게 적절한 귀속이나 허가 없이 수집되었으며, AI가 생성한 결과물에 대한 법적·윤리적 논쟁을 촉발하고 있다.

## 왜 중요한가
실무 개발자는 AI가 제시한 코드를 그대로 채택하는 경우가 늘어나면서, 코드의 출처와 라이선스 관리가 어려워진다. 오픈소스로 공개되지 않은 AI 생성 코드는 향후 저작권 분쟁 위험을 높이고, 오픈소스 생태계의 신뢰성을 훼손할 수 있다.
