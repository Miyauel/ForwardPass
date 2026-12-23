---
title: 'Show HN: 로컬 기기에서 실행되는 무료 오픈소스 TTS 생성기 ''MesmerTools'''
date: '2026-12-24'
url: https://news.hada.io/topic?id=39579&utm_source=geeknews&utm_medium=rss&utm_campaign=news
source: GeekNews
summary: 가입 없이 브라우저에서 10가지 목소리로 텍스트를 음성 합성하며 기기 밖으로 데이터가 유출되지 않는 경량화된 오픈소스 TTS 생성기가
  HN에 소개되었습니다.
tags:
- show hn
- tts
- open source
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://social.news.hada.io/topic/39579/p972cb16c84e8182cf8f89747a710532
---

## 핵심 내용
- MesmerTools 무료 TTS는 브라우저 탭 안에서 10가지 영어 목소리로 실시간 합성하며, 가입이 필요 없고 입력 텍스트가 기기 밖으로 유출되지 않는다.
- Heart v4는 압축 모델 405kB, 전체 앱 다운로드 0.74MB이며, 실시간 대비 1,326배 속도와 첫 음성까지 1.3ms(런타임 컴파일·모델 로딩 포함 18ms)라는 기록을 보인다.
- i7-14700K 단일 스레드에서 200문장을 테스트한 결과, Heart v4는 같은 조건에서 Paradee v1.1보다 1,326배·73.2배 빠르게 동작한다.
- pdn v3 WebAssembly 엔진은 첫 구간을 1.3ms에 재생 시작하고, 스트리밍 재생을 지원해 전체 문장이 완성될 때까지 기다릴 필요가 없다.
- 품질 평가에서 Heart v4는 UTMOS 4.417, Whisper‑base WER 5.39%, Whisper‑large‑v3‑turbo WER 2.94%를 기록해 Paradee v1.1보다 낮은 오류율을 보인다.

## 주요 수치
**모델 별 크기·속도·지연**
| 모델 | 압축 모델 크기 | 전체 앱 다운로드 | 실시간 대비 속도 배수 | 첫 음성 지연 |
|---|---|---|---|---|
| Paradee v1.1 | 760만 매개변수 (크기 미제시) | - | 73.2배 | 3.6초 |
| Heart v2g+ | - | 1.62MB | 547배 | 3.0ms |
| Heart v3 | 646kB | 0.98MB | 990배 | 1.6ms |
| Heart v4 | 405kB | 0.74MB | 1,326배 | 1.3ms (런타임 컴파일·모델 로딩 포함 18ms) |

**품질 지표**
| 모델 | UTMOS | Whisper‑base WER | Whisper‑large‑v3‑turbo WER |
|---|---|---|---|
| Kokoro‑82M | 4.520 | 5.67% | 3.35% |
| Paradee v1.1 | 4.391 | 5.85% | 3.07% |
| Heart v3 | 4.447 | 5.74% | 2.98% |
| Heart v4 | 4.417 | 5.39% | 2.94% |

## 배경
전통적인 텍스트‑투‑스피치 서비스는 클라우드 서버에 음성 합성 요청을 보내야 하며, 개인정보 유출 위험과 네트워크 지연이 문제였다. MesmerTools는 완전 오픈소스이며, 모델과 엔진을 브라우저 내 WebAssembly로 실행해 로컬에서만 처리한다.

## 왜 중요한가
데이터가 외부로 나가지 않는 프라이버시 보호와 0.74 MB 이하의 초소형 다운로드 크기로 언제 어디서든 빠르게 TTS를 사용할 수 있다. 실시간 대비 1,326배라는 속도 향상은 웹 기반 음성 서비스의 활용 범위를 크게 확대한다.
