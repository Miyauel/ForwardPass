---
title: Rust와 Metal 기반의 고효율 LLM 구동 엔진 'Inferrax' 공개
date: '2026-12-24'
url: https://github.com/erfanzar/inferrex
source: Hacker News
summary: 러스트(Rust)와 애플 메탈(Metal)을 활용하여 95B MoE 모델을 23 GiB 메모리에서 구동할 수 있는 오픈소스 엔진 'Inferrax'가
  Hacker News 상위에 올랐습니다. 로컬 기기에서 대형언어모델을 효율적으로 실행하려는 개발자들에게 주목받고 있습니다.
tags:
- llm
- rust
- open source
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/8fba4213c932b6fe0e64d3e9a5a5217a79ba7bc55f043854dc215edbd93e4521/erfanzar/inferrax
---

## 핵심 내용
- 러스트(Rust)와 애플 메탈(Metal) 기반으로 처음부터 새로 작성된 오픈소스 추론 전용 LLM 엔진 'Inferrax'가 공개되었다.
- 파이썬, MLX 런타임, llama.cpp 없이 SafeTensors 체크포인트를 mmap으로 직접 읽어 95B MoE 모델 등을 통합 메모리에서 효율적으로 구동한다.
- Metal 4.1 NAX 커널 및 SLRU GPU 전문가 슬랩 풀(Slab Pool) 등을 활용해 macOS 스왑 사용 없이 저용량 메모리 환경에서도 고성능을 제공한다.
- OpenAI 및 Anthropic 호환 HTTP/SSE 서버를 내장하고 있어 관련 SDK나 Claude Code와 직접 연동이 가능하다.
- 애플 실리콘(Apple Silicon) macOS 환경을 지원하며 MIT 라이선스로 배포된다.

## 주요 수치

**성능 및 메모리 비교 (Apple M5 Max)**

| 엔진 및 모드 | 코딩 디코딩 | 코딩 TTFT | 챗 디코딩 | 챗 TTFT | 피크 물리 메모리 | 
|---|---|---|---|---|---|
| Apple MLX (mlx 0.32.5, 전체 로드) | 81.5 tok/s | 55.4 ms | 84.9 tok/s | 65.4 ms | 19.72 GiB | 
| inferrax (일반 그리디) | 182.8 tok/s | 71.0 ms | 181.1 tok/s | 88.2 ms | 11.0–12.5 GiB | 
| inferrax + DFlash2 (mxfp4, 정확한 패리티) | 274.9 tok/s | 74.3 ms | 227.5 tok/s | 92.7 ms | 12.51 GiB | 

**메모리 프로필 및 제한 설정 (Apple M5 Max/Pro)**

| 엔진 및 메모리 프로필 | 웜 디코딩 | 웜 TTFT | MTP Acc | 피크 물리 메모리 | 추가된 스왑 | 
|---|---|---|---|---|---|
| Apple MLX (mlx 0.32.5 + omlx 0.8.8, 전체 로드) | 58.8 tok/s | 72–82 ms | — | 42.62 GiB | +5.20 GiB | 
| inferrax mxfp4 + MTP (12 GiB 제한) | 25.5 tok/s | 572 ms | 61.4% | 16.08 GiB | 0.00 GiB | 
| inferrax mxfp4 + MTP (16 GiB 제한) | 52.8 tok/s | 253 ms | 61.2% | 20.32 GiB | 0.00 GiB | 
| inferrax mxfp4 + MTP (19 GiB 제한 - M5 프로) | 91.1 tok/s | 166 ms | 66.4% | 23.19 GiB | 0.00 GiB | 
| inferrax mxfp4 + MTP (28 GiB 제한 - 전체 웜) | 160.1 tok/s | 105 ms | 61.3% | 24.95 GiB | 0.00 GiB | 

**포맷별 공유 RAM 및 정확도**

| 포맷 | 공유 RAM | 평균 KLD | Top-1 / Top-5 | 일반 (lookahead=0) | 내장 MTP (lookahead=3) | 
|---|---|---|---|---|---|
| native (기본값) | 4.31 GiB | 0.00000 | 100.0% / 100.0% | 72.6 tok/s | 140.8 tok/s | 
| bf16 | 7.92 GiB | 0.00170 | 98.4% / 100.0% | 42.7 tok/s | 103.7 tok/s | 
| int8-row | 4.08 GiB | 0.00259 | 98.0% / 100.0% | — | — | 
| mxfp8 | 4.19 GiB | 0.00718 | 95.5% / 100.0% | — | — | 
| nvfp4 | 2.76 GiB | 0.07640 | 83.3% / 99.2% | 106.4 tok/s | 171.1 tok/s | 
| mxfp4 | 2.67 GiB | 0.07791 | 86.5% / 100.0% | 111.3 tok/s | 160.1 tok/s | 
| int4-row | 2.57 GiB | 0.21265 | 76.7% / 97.1% | 117.5 tok/s | 175.0 tok/s | 

## 왜 중요한가
로컬 기기에서 대형언어모델(LLM)을 실행할 때 전체 모델을 메모리에 로드해야 했던 기존 방식의 한계를 극복하여, 제한된 통합 메모리를 가진 맥(Mac)에서도 대규모 MoE 모델을 스왑 없이 고속으로 구동할 수 있게 바꾼다. 개발자들은 파이썬이나 무거운 런타임 의존성 없이 표준화된 OpenAI 및 Anthropic API를 통해 로컬 모델을 손쉽게 활용할 수 있다.
