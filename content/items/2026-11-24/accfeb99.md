---
title: Vercel AI Gateway, 추론 경로 외 프롬프트 유출 감지하는 ZDR 감사 도입
date: '2026-11-24'
url: https://vercel.com/changelog/ai-gateway-now-runs-canary-zdr-audits
source: Vercel Blog
summary: Vercel의 AI 게이트웨이가 추론 경로 외부에서 프롬프트 내용이 읽히는 것을 감지하기 위해 추론 제공자를 상대로 카나리 ZDR(Zero
  Data Retention) 감사 기능을 실행하기 시작했습니다.
tags:
- ai gateway
- security
- vercel
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://assets.vercel.com/image/upload/contentful/image/e5382hct74si/caf87daafd0ddb7f57c786db/eb9a47f637fe4180dd745c8b86b04cfc/canary-zdr-audits-og.jpg
---

## 핵심 내용
- Vercel AI Gateway가 추론 제공자를 대상으로 카나리 ZDR 감사를 실행해, 추론 경로 외에서 프롬프트가 읽히는 상황을 탐지한다.
- 각 감사 실행 시 고유 URL을 생성하고, 해당 URL은 특정 제공자·모델·감사 실행에만 비공개 매핑된다.
- 생성된 URL이 포함된 프롬프트를 정상 추론 경로로 전송하며, ZDR 적용 제공자와 비 ZDR 조합을 양성 대조군으로 함께 보낸다.
- ZDR 제공자는 프롬프트 내용을 보관·검사·크롤링하지 않아야 하므로, 카나리 URL에 대한 요청이 발생하면 데이터 유출 가능성을 기록하고 제공자·모델·감사 실행 정보를 함께 저장한다.
- 카나리 감사는 계약상의 ZDR 협정 및 독립 감사와 병행해 사용되며, 이를 대체하지 않는다.

## 배경
ZDR(Zero Data Retention) 계약과 시점 기반 보안 감사는 제공자가 데이터를 어떻게 처리해야 하는지를 정의하지만, 실제 운영 인프라가 지속적으로 변동한다. 이러한 변동성을 보완하기 위해 Vercel은 카나리 감사를 도입해 실시간 탐지 레이어를 추가하였다.

## 왜 중요한가
실무 개발자는 프롬프트에 포함된 민감한 정보가 외부에 노출되는 위험을 최소화해야 한다. 카나리 ZDR 감사는 데이터 유출을 조기에 감지해 신속한 대응을 가능하게 하며, 규정 준수와 고객 신뢰 확보에 직접적인 도움이 된다.
