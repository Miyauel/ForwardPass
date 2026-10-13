---
title: SSD 활용해 RAM보다 큰 MoE 언어 모델 실행하는 추론 엔진 Janas
date: '2026-10-14'
url: https://news.hada.io/topic?id=35298
source: GeekNews
summary: Janas는 NVMe SSD에서 전문가 가중치를 읽어 RAM에 맞지 않는 MoE 언어 모델을 일반 PC에서 실행하는 추론 엔진이다.
  자주 사용되는 전문가 부분은 메모리에 캐시해 GPU 없이도 작동한다.
tags:
- agent
- moe
- hardware
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://social.news.hada.io/topic/35298?v=1a891a543e9f5f6d89597cacbc83dd67
---

## 핵심 내용
- Janas는 NVMe SSD에서 전문가 가중치를 읽고 자주 사용하는 부분을 메모리에 캐시하여, RAM에 다 들어가지 않는 MoE 언어 모델을 일반 PC에서 GPU 없이 실행하는 추론 엔진이다.
- Core Ultra 9 185H와 내장 Arc GPU, 32GB RAM 노트북에서 48.4GB Qwen3-Next-80B-A3B 모델을 초당 24토큰으로 실행해 같은 기기의 llama.cpp(2.8토큰/초)보다 빠른 속도를 기록했다.
- 다음 토큰을 미리 생성하고 모델이 검증하는 초안 기반 생성 방식을 적용할 경우, Qwen3-Next-80B 모델의 채팅 속도가 37토큰/초까지 향상된다.
- 터미널 채팅, 코드 자동완성, HTTP API 및 MCP 연동을 제공하며 GGUF 파일을 자체 `.jns` 형식으로 변환하여 사용할 수 있다.
- C 기반으로 개발되었으며 Linux 및 Windows x86-64를 지원하는 초기 실험 단계의 소프트웨어이다.

## 주요 수치
**32GB 노트북 측정 결과 (Debian 13, Core Ultra 9 185H, 내장 Arc GPU, 32GB DDR5 RAM, 읽기 약 5.7GB/초 NVMe SSD)**

| 모델 | 프롬프트 처리 (Janas / llama.cpp) | 생성 (Janas / llama.cpp) |
| --- | --- | --- |
| Qwen3-Next-80B-A3B, 48.4GB | 62 / 16토큰/초 | 24 / 2.8토큰/초 |
| Qwen3-Coder-Next, 48.4GB | 66 / 14토큰/초 | 22 / 2.2토큰/초 |

## 배경
MoE(전문가 혼합) 구조는 모델의 모든 가중치를 매번 사용하는 대신 입력에 따라 일부 전문가를 선택해 계산하는 방식을 사용한다. Janas는 이러한 특성을 활용해 가중치를 디스크에 두고 필요한 전문가를 읽어오며 반복 사용하는 부분은 RAM에 유지하는 방식으로 작동한다.

## 왜 중요한가
실무 개발자들은 고가의 GPU나 대용량 RAM 서버 없이도 일반 PC 환경에서 대규모 MoE 언어 모델을 로컬로 구동하고 개발 도구와 연동할 수 있다. 다만 집중적인 SSD 읽기와 메모리 캐시로 인해 다른 프로그램이 느려질 수 있으며 현재는 초기 실험 단계이다.
