---
title: 엔비디아, AI 에이전트 스킬 보안 스캐너 'SkillSpector' 오픈소스 공개
date: '2026-10-27'
url: https://github.com/NVIDIA/SkillSpector
source: GitHub Trending
summary: 엔비디아가 AI 에이전트의 확장 스킬 및 툴에 내포된 보안 취약점을 탐지하는 정적·동적 분석 도구 'SkillSpector'를 오픈소스로
  공개했습니다. 프롬프트 인젝션, 민감 데이터 유출 경로, 공급망 취약점을 사전에 스캔해 안전한 에이전트 생태계를 구축할 수 있도록 지원합니다.
tags:
- security
- agent
- tooling
by: crawler/gemini/gemini-flash-latest
detailBy: crawler/openrouter/openrouter/free
image: https://opengraph.githubassets.com/0e775ed18833e29abfbd8377080f50a868929d6ccd1f3aadcd864456fb6e8899/NVIDIA/SkillSpector
---

## 핵심 내용
- 엔비디아가 AI 에이전트 스킬(확장 도구)의 보안 취약점을 정적·동적으로 분석하는 오픈소스 도구 **SkillSpector**를 공개함
- 연구 데이터셋 31,132개 스킬 분석 결과 **26.1%가 취약점을 포함**, **5.2%가 악의적 의도 의심**으로 나타남
- **71개 취약점 패턴**(17개 카테고리: 프롬프트 인젝션, 데이터 유출, 권한 상승, 공급망, 과도한 에이전시, 출력 처리, 시스템 프롬프트 누출, 메모리 포이즈닝, 도구 오용, 로그 에이전트, 거부 우회, 트리거 남용, 위험 코드 AST, 테인트 추적, YARA 시그니처, MCP 최소 권한, MCP 도구 포이즈닝)을 탐지
- 2단계 분석: 빠른 정적 분석 + 선택적 LLM 의미론 평가, OSV.dev 실시간 CVE 조회(오프라인 폴백 지원)
- 터미널·JSON·Markdown·SARIF 다중 출력, 0~100 위험도 점수·심각도 라벨·권장사항 제공, 베이스라인/오탐 억제 기능 내장
- 설치: `uv tool install git+https://github.com/NVIDIA/skillspector.git` 또는 Docker(`make docker-build`), Python 3.12-slim 기반
- 인제스트 상한: **100 MiB**(URL/zip/Git), **zip 엔트리 10,000개**, 파일당 **1 MB** 분석 상한 — 초과 시 `IngestLimitExceededError`로 실패-닫힘
- 배치 스캔(`contrib/batch_scan`), MCP 레지스트리 비교 모드, 제외 패턴(`--exclude`), 다중 LLM 프로바이더 풀 지원

## 주요 수치
**연구 데이터셋 취약점 통계**
| 지표 | 값 |
|------|-----|
| 분석 대상 스킬 수 | 31,132개 |
| 취약점 포함 비율 | 26.1% |
| 악의적 의도 의심 비율 | 5.2% |

**탐지 규칙 및 분석 한도**
| 항목 | 값 |
|------|-----|
| 취약점 패턴 수 | 71개 |
| 카테고리 수 | 17개 |
| 인제스트 최대 바이트 | 100 MiB |
| zip 최대 엔트리 수 | 10,000개 |
| 파일당 분석 최대 바이트 | 1 MB |

**지원 출력 포맷**
| 포맷 | 용도 |
|------|------|
| Terminal | 기본 예쁘게 출력 |
| JSON | 머신 리더블 |
| Markdown | 문서화 |
| SARIF | CI/CD·IDE 연동 |

## 배경
AI 에이전트(Claude Code, Codex CLI, Gemini CLI 등)가 사용하는 스킬/도구는 암묵적 신뢰 하에 실행되며 검증 과정이 미흡함. 엔비디아는 NVIDIA Verified Skills 파이프라인의 일부로 스캔·평가·서명 후 카탈로그에 게시하는 체계를 구축했고, 이를 오픈소스로 공개해 생태계 전체가 설치 전 안전성을 검증할 수 있게 함.

## 왜 중요한가
- 실무 개발자는 `skillspector scan ./my-skill/` 한 줄로 프롬프트 인젝션·데이터 유출·공급망 취약점 등을 설치 전에 자동 탐지 가능
- SARIF 출력으로 GitHub Actions·GitLab CI 등 파이프라인에 바로 통합해 게이트 역할을 수행할 수 있음
- 베이스라인 기능으로 이미 검토한 오탐을 억제해 재스캔 시 **새로운 이슈만** 표면화, 위험도 점수도 미검토 건만 반영되므로 노이즈 감소
- Docker·uv·배치 스캔·MCP 레지스트리 비교 등 운영 환경 즉시 적용 가능한 도구 체인 제공
