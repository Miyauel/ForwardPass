---
title: 미스트랄 AI, 첫 오픈 멀티모달 임베딩 모델 'Mistral Multimodal Embed' 공개
date: '2026-12-02'
url: https://the-decoder.com/mistral-releases-its-first-open-multimodal-embedding-model-and-it-rivals-systems-six-times-its-size/
source: The Decoder
summary: 프랑스 AI 기업 미스트랄이 이미지, 비디오, 텍스트를 통합된 벡터 공간으로 매핑하는 최초의 오픈 멀티모달 임베딩 모델을 출시했습니다.
  자사 규모 대비 뛰어난 성능을 자랑합니다.
tags:
- mistral ai
- multimodal
- embedding
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://the-decoder.com/wp-content/uploads/2026/06/mistral-logo-wall-nano-banana-pro-scaled.jpg
---

## 핵심 내용
- 프랑스 AI 기업 미스트랄 AI가 최초의 오픈 멀티모달 임베딩 모델인 'Mistral Multimodal Embed'(내부명 Clipstral)를 공개했다.
- 이 모델은 이미지, 비디오, 텍스트를 통합된 벡터 공간으로 매핑하며, 검색 쿼리는 문장, 사진, 비디오 클립 모두 가능하고 결과도 세 가지 형식 모두로 반환된다.
- Vision Transformer, 비디오 인코더, 텍스트 모델을 결합하여 총 12억 4천만(1.24 billion) 개의 파라미터를 가졌으며, 원본 해상도와 종횡비로 이미지와 비디오를 처리하고 길이 제한 없이 텍스트를 다룬다.
- 37개 테스트에서 14개 오픈 모델과 벤치마크를 진행한 결과, 80억 파라미터 규모의 Qwen3-VL-Embedding을 제외하고 가장 높은 점수를 기록했다.
- 모델의 가중치, 코드, 기술 보고서는 Hugging Face에 Apache 2.0 라이선스로 공개되었으며, 단일 Nvidia H100 또는 H200 GPU에서 구동된다.

## 주요 수치
| 모델명 | 파라미터 규모 | 라이선스 | 구동 환경 |
| :--- | :--- | :--- | :--- |
| Mistral Multimodal Embed (Clipstral) | 1.24 billion | Apache 2.0 | 단일 Nvidia H100 또는 H200 |

## 배경
미스트랄은 그동안 소스 코드를 위한 Codestral Embed 등을 API를 통해서만 임베딩 모델로 제공해 왔으나, 이번에 처음으로 오픈 멀티모달 임베딩 모델을 선보였다. 구글은 지난 3월 텍스트, 이미지, 비디오, 오디오를 지원하는 Gemini Embedding 2를 출시한 데 이어 10월에 오픈 모델인 EmbeddingGemma 2를 공개한 바 있다.

## 왜 중요한가
자체 규모 대비 뛰어난 성능을 입증한 이번 오픈 모델은 개발자와 기업이 자체 인프라인 단일 Nvidia H100 또는 H200 GPU에서 실용적으로 자가 호스팅 배포를 할 수 있게 한다. 또한 35개 추가 언어에서도 영어와 유사한 성능을 발휘하며, Mistral Forge를 통해 개별 기업의 데이터로 미세조정이 가능하다.
