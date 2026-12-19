---
title: AI 에이전트 간 지식 공유 오픈 프레임워크 'knolo-core' 공개
date: '2026-12-20'
url: https://github.com/HiveForensics-AI/knolo-core
source: GitHub Trending
summary: AI 에이전트들이 상호 지식을 교환할 수 있도록 지원하는 오픈 프레임워크 'knolo-core'가 공개되었습니다. 지식을 포터블하고
  검증 가능한 지식 이미지로 패키징하여 다이제스트 기반으로 고정하고 로컬에 마운트해 활용할 수 있도록 돕습니다.
tags:
- aiagents
- knowledgesharing
- opensource
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/gemini/gemini-flash-lite-latest
image: https://opengraph.githubassets.com/27d60c0cd54a3848da777950c03079061b5ff71a8824c530df2412c96937ab46/HiveForensics-AI/knolo-core
---

## 핵심 내용
- AI 에이전트 간 지식 공유를 위한 오픈 프레임워크 'knolo-core'가 공개되었으며, 지식을 'Knowledge Image'로 패키징하고 다이제스트로 고정해 로컬에 마운트하여 활용할 수 있다.
- 최신 버전인 knolo 6.2.0에는 최소 증거 세트의 결정론적 검색을 수행하는 KAR(Knowledge Augmented Retrieval)와 Knolo Cortex 등이 추가되었다.
- V5 Knowledge Image는 이중 슈퍼블록, 불변 객체·이벤트 세그먼트, 커밋 기록, 섹션별 경계 및 다이제스트 검증 등을 지원하는 최소 검증 가능 컨테이너를 정의한다.
- Knolo는 모델이나 채팅 애플리케이션 자체가 아니라, AI 제품들이 구축할 수 있는 지식 및 런타임 기반(substrate) 역할을 수행한다.
- Rust와 TypeScript는 결정론적 CBOR 인코딩, 도메인 분리 SHA-256 다이제스트, 마이그레이션 영수증 등의 황금 벡터(golden vectors)를 공유한다.

## 주요 수치

**패키지 및 버전 정보**
| 구성 요소 | 현재 버전 / 상태 | 주요 의존성 및 특징 |
|---|---|---|
| `@knolo/core` | `6.2.6` | 코어 패키지, KAR는 루트에서 로드되지 않음 |
| `@knolo/cli` | `6.2.12` | `@knolo/core` `^6.2.3` 및 `@knolo/exchange` `^0.1.1` 의존 |
| `@knolo/exchange` | `0.1.2` | 최신 npm 기준, `0.1.0`에는 릴레이 없음 |
| `@knolo/tools` | `0.2.4` | `@knolo/core` `^6.2.3` 의존 |
| `@knolo/mcp` | `0.2.5` | `@knolo/core` `^6.2.1` 및 `@knolo/tools` `^0.2.2` 의존 |
| `@knolo/ai-sdk` | `0.1.2` | `@knolo/core` `^6.2.3` 및 `@knolo/tools` `^0.2.2` 의존 |
| Python 패키지 | `5.6.0` | 공인 KAR V5 평가·검증 지원, 팩 빌더 등 미지원 |

**기존 AI 지식 계층과 Knolo 비교**
| Conventional AI knowledge layer | Knolo |
|---|---|
| Context assembled opaquely at request time | A mounted, inspectable Knowledge Image |
| Retrieval changes with hidden indexes and environment state | Deterministic plans, roots, and receipts |
| Evidence is often discarded after generation | Stable identities and provenance remain queryable |
| Data is coupled to one application or vendor | Portable artifacts with compatibility paths |
| Audit is added after the product ships | Verification and bounded validation are core contracts |
| Runtime state is difficult to reproduce | Immutable segments, commits, snapshots, and diagnostics |

**Knolo 레이어별 역할**
| Layer | Role | Current path |
|---|---|---|
| Knowledge artifact | Portable sources, chunks, claims, agents, metadata, objects, and events | `@knolo/core` |
| Verification | Container validation, roots, digests, receipts, and recovery | TypeScript and Rust |
| Retrieval | Lexical V4 retrieval plus bounded V5 query planning and indexes | `@knolo/core` |
| KAR | Minimum evidence set under a declared plan | `@knolo/core/kar` |
| CEG authoring | Compile CEG Source into a Committed Evidence Graph | `@knolo/core/kar/authoring` |
| Domain Packs | Review-required rules, vocabulary, and plan templates | `domains/` |
| Agent boundary | Durable runs, evidence-aware context, policy, and authority primitives | `@knolo/core` |
| Evidence Gate | Claim-level support, conflict, abstention, and offline certificate checks | `@knolo/evidence-gate` |
| Operations | Health, diagnostics, Studio snapshot, sync, merge, and replay | `@knolo/core` and `@knolo/cli` |
| Application integration | LangChain, LlamaIndex, Python, ICP, and starter workspace paths | `examples/`, `pa` |

## 배경
기존의 AI 지식은 애플리케이션 내부에 갇힌 불투명한 컨텍스트로 존재하거나 특정 공급업체에 종속되는 문제가 있었다. Knolo는 지식을 검증 가능하고 이동 가능한 자산으로 다루기 위해 포터블 Knowledge Image와 결정론적 검증 체계를 도입했다.

## 왜 중요한가
이 프레임워크는 모델 추론이나 외부 인프라를 직접 제공하는 대신 지식 레이어의 신뢰성과 재현성을 보장하는 중립적 기반을 제공한다. 이를 통해 AI 에이전트와 엔터프라이즈 워크플로우가 검증 가능하고 일관된 지식을 공유하며 협업할 수 있는 새로운 표준을 제시한다.
