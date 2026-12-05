---
title: 소비자용 하드웨어 통합 인퍼런스 엔진 'Strata' 공개
date: '2026-12-06'
url: https://github.com/Niko1221/Strata
source: GitHub Trending
summary: 인텔, AMD, 엔비디아, 애플 등 다양한 소비자 하드웨어에서 대형 AI 모델을 원클릭으로 설치하고 구동할 수 있는 인퍼런스 엔진
  'Strata'가 공개되었다.
tags:
- inference
- hardware
- open source
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/751bb58202a403d3eca660e2d5afaba5f250e3d031b3f0ffa8d4a6d2139c189f/Niko1221/Strata
---

## 핵심 내용
- 데스크탑이나 코딩 도구에서 계정 없이 무료로 대형 AI 모델을 로컬 환경에 설치하고 실행할 수 있는 오픈소스 인퍼런스 엔진 'Strata'가 공개되었다.
- 추천 제공자로는 ISTA-DASLab과 Unsloth 등이 있으며, Qwen4-35B-A3B, Qwen3.8-Flash-Next, Tencent Hy4-Flash, Inkling 2 Mini 등의 모델과 팩을 지원한다.
- Windows, Linux, Mac 운영체제를 지원하며, 첫 실행 시 사용자의 그래픽 카드에 맞는 엔진을 다운로드한다.
- 터미널을 선호하는 사용자를 위해 `strata launch` 명령어를 제공하며, Claude Code, Codex CLI, OpenCode 등 OpenAI 및 Anthropic 호환 API를 사용하는 도구들과 연동할 수 있다.
- NVIDIA GeForce RTX 20/30/40/50 시리즈, AMD Radeon 및 Ryzen AI Max, Intel Arc(Linux), Apple Silicon(M1 이상) 등의 하드웨어를 지원한다.

## 주요 수치
**Qwen4-35B-A3B 모델 팩**

| 팩 종류 | 크기 | 권장 하드웨어 |
|---|---|---|
| Strata Compact | 11.49 GB | 12 GiB 그래픽 카드 |
| Strata Balanced | 22.64 GB | 24 GiB 그래픽 카드 |
| Strata Ultra | 28.08 GB | 32 GiB 그래픽 카드 |

**Tencent Hy4-Flash 팩**

| 팩 종류 | 시스템 RAM | 그래픽 카드 |
|---|---|---|
| SQ-64 | 64 GiB | 8, 12 또는 16 GiB |
| SQ-96 | 96 GiB | 8 또는 12 GiB |
| SQ-128 | 128 GiB | 8 또는 12 GiB |

**지원 하드웨어**

| 지원 하드웨어 | 설정 가이드 |
|---|---|
| NVIDIA GeForce RTX 20 / 30 / 40 / 50 series | NVIDIA setup |
| AMD Radeon RX 7700 / 7800 / 7900, RX 9060 / 9070, AI PRO R9700 | AMD setup |
| AMD Radeon RX 6800 / 6900 · experimental | RX 6000 setup |
| Intel Arc · Linux | Intel setup |
| Apple Silicon · M1 or newer | Mac setup |
| AMD Ryzen AI Max · Strix Halo | Strix Halo setup |
| NVIDIA DGX Spark · Linux | DGX Spark setup |

## 왜 중요한가
사용자가 다양한 제조사의 소비자용 하드웨어에서 복잡한 설정 없이 대형 AI 모델을 로컬 환경에 쉽게 구축하고 활용할 수 있는 길을 열어준다. 특히 개발 도구와의 유연한 연동을 지원함으로써 로컬 AI의 접근성을 크게 높인다.
