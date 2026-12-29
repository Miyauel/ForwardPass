---
title: 실시간 전이중 음성 AI 모델 'LLaDA3.0-Live' 오픈소스 공개
date: '2026-12-30'
url: https://huggingface.co/papers/2612.44721
source: HF Daily Papers
summary: 듣기와 말하기, 위임 처리를 동시에 수행하는 오픈소스 실시간 전이중(Full Duplex) 음성 대화 모델 'LLaDA3.0-Live'가
  공개되었습니다. 스트리밍 오디오 인코더와 7.9B MoE(활성 1.3B) 언어 모델 백본을 결합해 끊김 없는 음성 대화와 실시간 에이전트 위임
  작업을 구현했습니다.
tags:
- opensource
- voiceai
- fullduplex
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2612.44721/gradient.png
---

## 핵심 내용
- LLaDA3.0-Live는 오픈소스 실시간 전이중(full‑duplex) 음성‑음성 모델이며, 스트리밍 오디오 인코더, 7.9B Mixture‑of‑Experts 언어 백본 Thinker(활성 1.3B), 그리고 스트리밍 오디오 디코더 Talker를 결합한다.
- Thinker는 자동회귀와 블록 디퓨전 목표를 공동 최적화해 자체 추측 디코딩(self‑speculative decoding)을 수행, 지연 시간을 최소화한다.
- Talker는 첫 프레임 지연을 약 10 ms 수준으로 구현하고, 억양·감정·방언·비언어적 요소를 세밀하게 제어한다.
- LLaDA3.0‑Live는 Artificial Analysis Intelligence Index Conversational Dynamics 벤치마크에서 94.3점(600 ms 중단·990 ms 재개 지연)과 Full‑Duplex‑Bench v3에서 53점을 기록했으며, GPT‑Realtime‑2보다 스트리밍 음성 합성 품질이 우수하다.
- 모델은 대화 중 일시정지, 백채널, 중단 등 다양한 상호작용을 통합 타임라인에 맞춰 처리하고, 검색·컴퓨터 사용 에이전트와 같은 고급 위임 작업을 대화 흐름과 분리해 실행한다.

## 왜 중요한가
실시간 전이중 음성 모델은 인간과 AI 간의 자연스러운 대화를 가능하게 하며, 지연을 최소화해 사용자 경험을 크게 향상시킨다. LLaDA3.0‑Live는 오픈소스로 제공돼 연구·개발 커뮤니티가 고성능 전이중 인터페이스를 자유롭게 활용·확장할 수 있게 함으로써, 차세대 음성 기반 에이전트와 멀티모달 시스템의 발전을 가속화한다.
