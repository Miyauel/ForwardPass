# ForwardPass: 에이전트 작업 가이드

매일 AI 신기술 소식을 수집·요약해 정적 사이트로 발행하는 모노레포.
이 문서는 Claude Code, Codex 등 코딩 에이전트가 따르는 규칙이다.

## 구조

```
apps/web/            Astro 사이트. content/news 를 읽기만 한다
services/collector/  Python 수집기 (uv). collect → summarize 2단계
content/raw/         1단계 산출물: 수집 원본 JSON (YYYY-MM-DD.json)
content/news/        2단계 산출물: 발행용 Markdown (YYYY-MM-DD.md)
```

## 콘텐츠 계약 (content/news/*.md)

사이트(`apps/web/src/content.config.ts`)와 수집기(`store.save_digest`)는 이 형식을 공유한다.
형식을 바꿀 때는 두 곳을 함께 고친다.

```markdown
---
title: 오늘의 헤드라인 (30자 내외)
date: 'YYYY-MM-DD'
summary: 오늘 전체를 한 줄로 요약
tags: [llm, agent]           # 소문자 영문. 모든 항목 태그를 모은 것 (자동 계산)
generator: crawler/gemini/gemini-flash-latest, claude  # 항목 작성 주체 목록 (자동 계산)
itemCount: 8                 # 아래 ## 항목 수
image: https://...           # 대표 이미지 (이미지가 있는 첫 항목, 자동 계산)
---

## 기사 제목

![](https://원문-대표-이미지)  # 있을 때만 (images 가 채움)

한국어 2~3문장 요약. 무엇이 새롭고 왜 중요한지.

- 출처: [소스명](https://원문URL)
- 태그: llm, open-source
- 작성: claude                # 이 항목을 보탠 주체
- [자세히 보기 →](/posts/YYYY-MM-DD/<id>/)   # 상세가 있을 때 merge 가 자동으로 넣음
```

항목 상세는 `content/items/YYYY-MM-DD/<id>.md` 에 따로 저장된다 (id 는 URL 해시, merge 가 관리).

## 작업: "오늘 다이제스트에 보태줘" (Claude · Codex)

다이제스트는 하루 하나이고, 여러 작성 주체가 차례로 **항목을 보탠다**.
자체 크롤링(06:43 예약)이 기본 항목을 만들고, 에이전트는 빠진 소식을 더한다.
크롤링이 늦어져 에이전트가 먼저 올 수도 있다 (아래 '작성 주체와 일정').
예약 실행도 이 절차를 그대로 따른다.

1. **수집**: `npm run collect` (오늘 raw 가 이미 있으면 자동으로 건너뜀)
2. **이미 다룬 것 확인**: `npm run recent` → 오늘 포함 최근 7일 발행 항목(작성 주체 포함)
   URL 이 달라도 **같은 소식**(같은 발표를 다룬 다른 매체 기사)이면 고르지 않는다.
   후속 소식(정식 출시, 수치 공개 등 새 사실)은 써도 된다
3. **선별**: `content/raw/<오늘>.json` 을 읽고, 필요하면 원문을 직접 열어 확인한다.
   웹에서 직접 찾은 중요한 소식도 넣어도 된다 (원문 URL 필수).
   이미 있는 항목과 category 가 겹치지 않게, 빠진 영역(연구·오픈소스·국내 등)을 우선한다
4. **항목 파일 작성**: 저장소 밖 임시 경로(예: `/tmp/<by>.json`)에 아래 형식으로 쓴다

   ```json
   {
     "headline": "오늘 전체를 다시 본 헤드라인 (선택)",
     "summary": "오늘 전체 한 줄 요약 (선택)",
     "entries": [
       {"title": "제목", "url": "https://원문", "source": "출처명",
        "summary": "한국어 2~3문장", "tags": ["llm", "agent"],
        "detail": "## 핵심 내용
- ...
## 배경
...
## 왜 중요한가
..."}
     ]
   }
   ```
   `detail` 은 상세 페이지 본문이다 (아래 '상세 작성 기준'). 없으면 요약만 발행된다.
   이미 오늘 있는 항목(다른 주체가 쓴 것)이라도 상세가 없으면 같은 URL 로 `detail` 만 보내 붙일 수 있다
   headline/summary 를 주면 교체된다. 내가 보탠 항목이 오늘의 핵심을 바꿀 때만 준다.
   오늘 다이제스트가 아직 없으면 둘 다 필수다

5. **보태기**: `npm run merge -- --by <claude|codex> --file /tmp/<by>.json`
   중복(오늘 이미 있음, 최근 7일 발행)은 자동으로 빠지고 결과가 출력된다
6. **이미지·검증**: `npm run images` 로 대표 이미지가 없는 항목에 원문 og:image 를 채우고,
   `npm run validate` 통과를 확인한다. 원문이 막혀 이미지가 없으면 상세를 쓸 때 쓴 다른 출처의
   이미지 주소를 JSON 의 `image` 로 넣어도 된다 (이미지는 내려받지 않고 주소만 쓴다)
7. **커밋**: 사용자가 요청했거나 예약 실행일 때만.
   대상은 `content/raw/<오늘>.json`, `content/news/<오늘>.md`, `content/items/<오늘>/` 뿐이다.
   메시지: `content: digest <오늘> (<by>)` → `git pull --rebase` 후 push

### 상세 작성 기준

- 먼저 `npm run article -- --url <원문>` 으로 본문을 확인한다. 막히면(403 등) 같은 소식을 다룬
  다른 출처(공식 GitHub, 주요 매체)를 찾고, 상세 끝에 `> 출처: ...를 바탕으로 정리했다.` 를 남긴다
- 형식: `## 핵심 내용`(사실 3~6개, 수치·이름·날짜는 원문 그대로) → `## 주요 수치`(있을 때만) → `## 배경`(있을 때만) → `## 왜 중요한가`
- `## 주요 수치`: 원문에 벤치마크·가격·사양 표나 수치 비교가 있으면 **독자가 원문을 열지 않아도 되게**
  Markdown 표로 옮긴다. 숫자·단위·모델명은 원문 그대로 (`npm run article` 출력에 표가 Markdown 으로 나온다)
- 표를 제외한 본문 600~1500자. 원문 본문에 있는 사실만 쓴다. 요약(summary)이 본문과 어긋나면 요약을 고친다

규칙:
- 원문에 없는 사실을 지어내지 않는다. 불확실하면 그 항목을 빼라
- `content/news/*.md` 를 직접 편집하지 말고 merge 를 쓴다 (작성 주체 기록·중복 검사 때문)
- 날짜는 한국 시간(KST) 기준
- 콘텐츠 외 파일(코드, 설정)은 이 작업에서 수정하지 않는다

## 작성 주체와 일정

| 시각 (KST) | 주체 | 실행 위치 | 필수 |
|---|---|---|---|
| 06:43 (보조 07:43) | 자체 크롤링 + 무료 LLM (`crawler/<provider>/<model>`) | GitHub Actions | ✅ |
| 08:07 | Claude (`claude`) | Claude Code 예약 실행 | 선택 |
| 09:07 | Codex (`codex`) | Codex 예약 작업 | 선택 |

중복 판단은 저장소의 `content/raw`, `content/news` 기록을 공유한다. 별도 DB·MCP 는 없다.
시각은 예약 시각이다. GitHub 예약 실행은 몇 시간씩 늦게 시작하기도 해서 크롤링이 에이전트보다 늦게 올 수 있다.
순서가 바뀌어도 동작한다 (먼저 온 주체가 다이제스트를 만들고, 뒤에 온 주체가 보탠다).
