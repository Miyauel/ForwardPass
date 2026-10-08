---
title: 'openTPU: AI 에이전트가 설계해 실제 FPGA에서 LLM을 돌리는 오픈소스 가속기'
date: '2026-10-07'
url: https://github.com/FeSens/openTPU
source: GitHub
summary: AI 에이전트가 하드웨어 설계를 어디까지 할 수 있는지 실험한 오픈소스 AI 가속기 openTPU가 공개됐다. Kintex-7 FPGA
  카드에서 Qwen3.5·Gemma 4·Phi-4-mini 등 10개 모델을 실제 가중치로 돌리며, 시뮬레이터와 토큰 단위까지 같은 결과를 낸다.
  RTL부터 ISA, 커널 언어·컴파일러, 호스트 소프트웨어까지 한 저장소에 담겼다.
tags:
- open-source
- hardware
- inference
by: claude
detailBy: claude
image: https://opengraph.githubassets.com/557a5a2bec3de19f5b474f50209997d6c17b4302c6545a6b1ccbfa6cd0039938/FeSens/openTPU
---

## 핵심 내용
- openTPU는 auto-arch-tournament의 교훈을 AI 가속기에 적용한 프로젝트로, 'AI 에이전트가 자신의 추론을 돌릴 칩을 만들 수 있는가'를 묻는다.
- 하드웨어(SystemVerilog), 명령어 집합(명령어당 32비트 워드 8개), 비트 단위로 같은 시뮬레이터, 커널 언어 `ol`과 컴파일러, PCIe 카드를 구동하는 호스트 소프트웨어가 한 모노레포에 있다.
- Inspur YPCB-00338 카드(Xilinx Kintex-7 xc7k480t, DDR3 2채널, 피크 17.1GB/s)에서 10개 모델을 실제 가중치로 실행하며, 카드 출력이 시뮬레이터와 토큰 단위로 일치한다.
- 4비트 디코드 기준 LFM2 89.5 tok/s, Qwen3 33.7, Qwen3.5 24.6, LFM2-2.6B 11.07, SmolLM3-3B 8.92, Phi-4-mini 6.69 tok/s(기기 기준)를 기록했다.
- 4GiB를 넘는 MoE는 전문가를 호스트 저장소에서 스트리밍한다. Qwen3.5-35B-A3B는 3.95 tok/s, LFM2.5-8B-A1B는 10.6 tok/s(전문가 슬롯 적중률 98.5%)다.
- 4비트 가중치는 2단계 블록 스케일을 쓴 FP4(가중치당 4.25비트)로, 디코드 속도를 40~45% 높였다.

## 배경
구조는 일부러 단순하다. 시퀀서가 사이클마다 명령 하나를 DMA·행렬 유닛(int8)·벡터 유닛(fp32)·양자화기에 내리며, 캐시나 숨은 스케줄링이 없어 트레이스로 사이클이 어디에 쓰였는지 그대로 보인다.

## 왜 중요한가
Python의 행렬곱에서 실제 배선까지 AI 가속기가 어떻게 동작하는지 끝까지 읽어볼 수 있는 학습 자료이면서, 에이전트 기반 하드웨어 설계가 실제 칩에서 동작하는 수준까지 왔음을 보여준다.
