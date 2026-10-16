---
title: Fish의 Drama 3 TTS 모델, 고품질 음성 합성 제공
date: '2026-10-16'
url: https://huggingface.co/fishaudio/drama-3
source: HF Trending Models
summary: Fish가 공개한 Drama 3는 35B3A 규모의 Mixture-of-Experts 텍스트-음성 모델로, 높은 음질과 자연스러운
  발음을 제공한다. DGX Spark에서도 4bit 양자화로 효율적으로 실행 가능하다.
tags:
- tts
- model
- open-source
by: crawler/openrouter/nvidia/nemotron-3-super-120b-a12b:free
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://cdn-thumbnails.huggingface.co/social-thumbnails/models/fishaudio/drama-3.png
---

## 핵심 내용
- Fish Audio는 다중 캐릭터 장면과 장문 콘텐츠에 특화된 차세대 텍스트-음성 변환 모델인 Drama 3를 공개했다.
- 모델은 350억(35B) 파라미터 규모이며, 토큰당 3억(3B) 활성화 파라미터를 사용하는 Mixture-of-Experts(MoE) 텍스트 백본과 하이브리드(전체+선형) 어텐션을 탑재했다.
- 최대 16명의 화자를 지원하는 스피커 태그(`<|speaker:0|>`부터 `<|speaker:15|>`)를 제공하며, 긴 텍스트는 자동으로 청크로 분할되어 스트리밍된다.
- 출시 첫날부터 SGLang-Omni를 통해 실행할 수 있으며, SGLang-Omni 서버 배포 명령어를 제공한다.
- 라이선스는 Fish Audio Community License를 따른다.

## 주요 수치

**Drama 3 스트리밍 성능 (NVIDIA H200 GPU)**

| Concurrency | Throughput (frames/s) | TTFA p50 | TTFA p95 | RTF (mean) |
|---|---|---|---|---|
| 1 | 166.7 | 88.9 ms | 90.8 ms | 0.131 |
| 2 | 287.0 | 96.2 ms | 130.1 ms | 0.152 |
| 4 | 467.6 | 108.2 ms | 156.4 ms | 0.186 |
| 8 | 678.1 | 153.2 ms | 210.9 ms | 0.256 |
| 16 | 927.6 | 210.1 ms | 287.2 ms | 0.373 |
| 32 | 1,244.7 | 304.6 ms | 396.1 ms | 0.551 |
| 64 | 1,687.3 | 450.9 ms | 1,020.1 ms | 0.801 |

**보코더 배치별 Drama 3 스트리밍 성능**

| Vocoder placement | Concurrency | Throughput (frames/s) | TTFA p50 | TTFA p95 |
|---|---|---|---|---|
| Engine's GPU | 128 | 2,177 | 685 ms | 1,412 ms |
| Engine's GPU | 256 | 2,422 | 3,403 ms | 4,255 ms |
| Second GPU | 128 | 3,692 | 401 ms | 995 ms |
| Second GPU | 256 | 4,160 | 2,146 ms | 2,469 ms |

## 왜 중요한가
실무 개발자 관점에서 Drama 3는 멀티스피커 제어, 보이스 클로닝, 자연어 기반 제어 기능을 지원하여 복잡한 다중 캐릭터 오디오 콘텐츠 제작을 효율적으로 구현할 수 있게 돕는다. 또한 SGLang-Omni 연동과 보코더 GPU 분리 배포 설정을 통해 고동시성 환경에서도 낮은 TTFA(첫 오디오 생성 시간)와 높은 처리량을 확보할 수 있다.
