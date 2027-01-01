---
title: 오픈소스 음성 에이전트 구축 라이브러리 'speech-to-speech' 트렌딩
date: '2027-01-02'
url: https://github.com/huggingface/speech-to-speech
source: GitHub Trending
summary: 오픈소스 모델을 활용해 음성 에이전트를 구축할 수 있는 허깅페이스의 'speech-to-speech' 저장소가 주목받고 있습니다.
tags:
- voice agent
- open source
- speech recognition
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/11869057693b9cc9b5ac6a4b2e39d3ee9d8fc69f9b8ca81bc5ff663f172fac34/huggingface/speech-to-speech
---

## 핵심 내용
- 허깅페이스가 공개한 오픈소스 음성 에이전트 구축 라이브러리 'speech-to-speech'가 주목받고 있다.
- 기본 파이프라인은 Silero VAD, Parakeet TDT, Qwen3.5-4B, Qwen3-TTS로 구성되며 모든 단계는 교체 가능하다.
- API 키나 클라우드 서비스 없이 로컬 컴퓨터에서 완전히 실행되며, WebSocket 및 WebRTC를 통한 OpenAI Realtime 프로토콜을 지원한다.
- CPython 3.11부터 3.14 버전을 지원하며(3.11 권장), Python 3.10은 지원이 종료되었다.
- 리눅스, Apple Silicon 맥 등 플랫폼별 권장 모델과 설치 옵션을 제공한다.

## 주요 수치
**플랫폼별 LLM 권장 사양**
| 플랫폼 | LLM | 권장 사양 |
|---|---|---|
| Apple Silicon Mac | Qwen3.5-4B 4-bit via MLX LM | 16 GB of unified memory |
| Linux / Windows with NVIDIA | Qwen3.5-4B via Transformers | 24 GB of VRAM |
| Other machines | Qwen3.5-4B via Transformers on CPU | Slow replies |

**CI 지원 플랫폼**
| 플랫폼 | 지원 CPython 버전 | 검증 내용 |
|---|---|---|
| Linux | 3.11, 3.12, 3.13, 3.14 | Full test suite and installed package smoke test |
| Apple Silicon macOS | 3.11, 3.12, 3.13, 3.14 | Installed package smoke test |

## 배경
이 라이브러리는 수천 대의 Reachy Mini 로봇의 대화 백엔드로 프로덕션 환경에서 구동되고 있다. 오픈소스 모델을 활용해 지연 시간이 짧은 음성 에이전트를 사용자의 컴퓨터에서 직접 실행할 수 있도록 설계되었다.

## 왜 중요한가
개발자들은 클라우드 API 의존성이나 비용 부담 없이 고성능 오픈소스 음성 에이전트를 로컬 환경에 구축하고 테스트할 수 있다. OpenAI Realtime 프로토콜과 호환되어 기존에 제작된 애플리케이션을 로컬 머신과 쉽게 연동할 수 있는 대안을 제공한다.
