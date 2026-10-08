---
title: llama.cpp, 호스트 메모리 MoE 전문가용 GPU 캐시 PR
date: '2026-10-08'
url: https://www.reddit.com/r/LocalLLaMA/comments/1x03xkc/llama_add_a_gpu_cache_for_moe_experts_kept_in/
source: r/LocalLLaMA
summary: llama.cpp에 호스트 메모리에 둔 MoE 전문가 가중치를 GPU에 LRU로 캐시하는 PR(#29887)이 올라왔다. 단일 GPU
  테스트에서 생성 속도가 14.95→19.26 tok/s로 올랐지만, 다른 환경에서는 개선이 미미하거나 듀얼 GPU에서 오히려 느려지는 결과도 보고되어
  아직 논의 중이다.
tags:
- local-llm
- inference
- open-source
by: claude
detailBy: claude
image: https://opengraph.githubassets.com/203f8b2d5fa5323a1fb8edea2052fcdd830865d40b1954c4a7bb3e18e47ed4ee/ggml-org/llama.cpp/pull/29887
---

## 핵심 내용
- PR [#29887](https://github.com/ggml-org/llama.cpp/pull/29887)은 VRAM에 다 들어가지 않아 **호스트 메모리에 둔 MoE 전문가(expert) 가중치**를 GPU의 **LRU 캐시**에서 실행한다. 캐시에 없는 것만 GPU로 올린다
- 옵션은 `--moe-cache-mib`(`llama_context_params::moe_cache_size`)이고, 최대 32토큰 배치까지 적용된다. **단일 GPU만** 지원한다
- 작성자 측정: Qwen3.8-Flash-Next UD-IQ3_XXS(78GB), RTX 5060 Ti 16GB, RAM 62GB, `--cpu-moe` 환경에서 `--moe-cache-mib 8000`을 켜면 **생성 속도 14.95 → 19.26 tok/s**. 프롬프트 처리 속도(~89 tok/s)는 그대로였다
- 다른 사용자 결과는 엇갈린다
  - 단일 GPU에서 캐시 효과 **1~5%**
  - 듀얼 GPU에서는 캐시 없을 때보다 **25~34% 느림**
  - 32GB 카드로 캐시 15GB를 잡은 실험은 적중률이 47%에서 58%로 올랐지만 PCIe 대역폭에 막혀 생성 속도는 11~19% 뒤처졌다. 프리필은 개선됐다(약 10K 토큰에서 630 → 728 t/s)
- 리뷰에서는 단순 LRU 대신 **전문가 사용 빈도를 반영한 교체 정책**이 필요하다는 의견과, 정책을 바꿔 끼울 수 있게 만들자는 제안이 나왔다

## 왜 중요한가
GPU 메모리가 부족한 환경에서 큰 MoE 모델을 돌리는 방법은 로컬 LLM 사용자에게 큰 관심사다. 다만 **하드웨어 구성에 따라 효과가 크게 달라지므로**, 적용하기 전에 내 환경에서 직접 측정해 봐야 한다. 아직 머지 전에 논의 중인 PR이다.

> 출처: Reddit 글이 링크한 GitHub PR 본문과 댓글을 바탕으로 정리했다.
