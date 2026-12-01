# ForwardPass

사이트: https://forward-pass-theta.vercel.app/

매일 AI 신기술 소식을 크롤링하고 LLM으로 요약해 공유하는 사이트. 전부 무료 티어로 운영한다.

## 아키텍처

```
┌───────────────────────── GitHub Actions (매일 06:43 KST) ─────────────────────────┐
│                                                                                   │
│  services/collector (Python)                                                      │
│    collect   ──▶ content/raw/2026-10-08.json                                      │
│    summarize ──▶ content/news/2026-10-08.md   ◀── 또는 Claude / Codex 가 작성      │
│                                                                                   │
└──────────────────────────────┬────────────────────────────────────────────────────┘
                               │ git push
                               ▼
                   Vercel ── apps/web (Astro) 빌드 ──▶ 정적 사이트
```

| 경로 | 역할 | 기술 |
|---|---|---|
| `apps/web` | 사이트 | Astro + [AstroPaper](https://github.com/satnaing/astro-paper) 테마 (npm workspace) |
| `services/collector` | 수집·요약 | Python 3.12, uv, feedparser, httpx |
| `content/` | 데이터 (Git = DB) | Markdown / JSON |
| `.github/workflows` | 스케줄 실행 | GitHub Actions cron |

**설계 원칙: 앱과 데이터를 분리한다.** 사이트는 `content/news/*.md`를 읽기만 한다.
그래서 Astro를 Next.js로 바꾸거나, 요약 주체를 Gemini에서 Claude로 바꿔도 다른 쪽은 손대지 않는다.
둘 사이의 약속은 [AGENTS.md](AGENTS.md)의 '콘텐츠 계약' 하나뿐이다.

## 시작하기

```bash
npm install          # 사이트 의존성
uv sync --all-packages  # Python 의존성
cp .env.example .env    # API 키 입력 (하나 이상)
npm run llm:check    # 키·모델 동작 확인

npm run collect      # 1단계: 수집만
npm run summarize    # 2단계: LLM 요약
npm run daily        # 1+2단계
npm run dev          # 사이트 로컬 실행 (http://localhost:4321)
```

## 작성 주체

다이제스트는 하루 하나이고, 여러 주체가 차례로 **항목을 보탠다**. 중복은 자동으로 빠진다.

| 시각 (KST) | 주체 | 필수 |
|---|---|---|
| 06:43 (보조 07:43) | 자체 크롤링 + 무료 LLM (GitHub Actions) | ✅ |
| 08:07 | Claude 예약 실행 | 선택 |
| 09:07 | Codex 예약 작업 | 선택 |

시각은 예약 시각이다. GitHub 예약 실행은 몇 시간씩 늦게 시작하기도 해서 자체 크롤링이 에이전트보다 늦게 올 수 있고,
그래도 순서와 상관없이 동작한다. 보조 실행은 앞 실행이 빠진 날만 실제로 일한다.

- **자체 크롤링**: 무료 LLM 여러 개(Gemini, Groq, OpenRouter)를 쓰고 실패하면 자동 폴백한다.
  채점(하루 한 번)은 고정 순서의 지정 모델로 하고, 서버 과부하 같은 일시적 실패는 1분 쉬고 다시 한다.
  상세 작성은 날짜·항목마다 시작 제공자를 돌려 한도를 골고루 쓴다.
  상세 작성은 20분 예산을 넘으면 남은 항목을 요약만 발행한다. 제공자·모델은 `services/collector/providers.yaml`에서 관리한다.
- **고르는 기준**: 후보마다 중요도 1~5점을 매겨 **3점 이상은 모두** 싣는다(2점 이하는 제외). 개수는 고정이 아니라
  그날 소식의 무게에 따라 달라진다 (상한 30개는 점수 부풀리기 방지선, 걸리면 Actions 경고). 채점 기록은 `content/state/selection/<날짜>.json`.
- **Claude · Codex**: [AGENTS.md](AGENTS.md)의 절차대로 빠진 소식을 보탠다.
  예약 설정은 [docs/agent-schedules.md](docs/agent-schedules.md) 참고.

중복 판단은 저장소의 `content/` 기록을 공유하는 방식이라 별도 DB나 MCP가 필요 없다.

```bash
npm run recent     # 오늘 포함 최근 7일 발행 항목 (작성 주체 포함)
npm run merge -- --by claude --file /tmp/claude.json   # 항목 보태기 (중복 자동 제외)
npm run validate   # 오늘 다이제스트 형식·중복 검사
npm run article -- --url https://...   # 원문 본문·대표 이미지 추출 (상세 작성용)
npm run images     # 오늘 항목의 대표 이미지(og:image 주소) 채우기
```

지난 날짜 채우기(백필): `uv run --package collector collector collect --backfill --date YYYY-MM-DD`
과거 데이터를 주는 소스만 쓰고(트렌딩 소스 제외), 그 날짜에 실제 발행된 기사만 남긴다.

브리핑 페이지는 요약만 보여주고, 각 소식의 **자세히 보기**(`/posts/<날짜>/<id>/`)에서
원문 본문을 바탕으로 한 상세 정리(핵심 내용·배경·왜 중요한가)를 보여준다.
자체 크롤링은 원문 본문을 가져올 수 있는 항목만 상세를 만들고, 나머지는 요약만 발행한다.

## 배포 설정

1. GitHub 저장소 → Settings → Secrets and variables → Actions
   - Secrets: `GEMINI_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`
     (있는 것만 등록하면 된다)
   - Settings → Actions → General → Workflow permissions: **Read and write**
   - 키 동작 확인: Actions → **llm-check** → Run workflow (키 값은 출력하지 않고 ok/fail 만 표시)
2. Vercel → New Project → 이 저장소 Import
   - Root Directory는 **저장소 루트 그대로** 둔다 (사이트가 루트의 `content/`를 읽음)
   - 빌드 설정은 루트의 `vercel.json`이 지정한다 (빌드 `npm run build`, 출력 `apps/web/dist`)
   - `content/raw`·`services`·`docs`만 바뀐 커밋은 빌드를 건너뛴다 (`ignoreCommand`)
3. `apps/web/astro-paper.config.ts`의 `url`을 실제 도메인으로 수정
   (링크 미리보기 이미지 주소가 이 값으로 만들어진다)

## 텔레그램 알림

매일 자동 수집 후 그날 브리핑(헤드라인, 소식 6개, 전체 링크)을 텔레그램으로 **하루 한 번** 보낸다.
Vercel 배포가 끝나 페이지가 열린 뒤에 보내고, 보낸 날짜는 `content/state/notified.json`에 기록한다.

1. @BotFather 로 봇을 만들고 토큰을 Secret `TELEGRAM_BOT_TOKEN` 으로 등록
2. 받을 곳 정하기
   - 개인: 봇과 대화를 열고 아무 메시지나 보낸다
   - 채널: 채널을 만들고 봇을 관리자로 추가한 뒤 채널에 글을 하나 올린다
3. Actions → **telegram** → Run workflow (`chats`) → 로그의 `chat_id` 를 Secret `TELEGRAM_CHAT_ID` 로 등록
4. Actions → **telegram** → Run workflow (`send`) 로 테스트 발송

```bash
npm run notify -- --dry-run   # 보낼 메시지 미리보기
```

## 소스 추가

`services/collector/sources.yaml`에 추가한다. 현재 62개 소스를 수집한다 (Reddit 은 차단돼 꺼 둠).

| 영역 | 소스 |
|---|---|
| 공식 발표 | OpenAI, Anthropic, Google AI, DeepMind, Meta AI, Google Research, Mistral AI |
| 해외 미디어 | TechCrunch AI, The Verge AI, MIT Technology Review, The Decoder, Ars Technica, Wired, IEEE Spectrum |
| 엔지니어링 블로그 | Hugging Face, GitHub (AI & ML), Cloudflare (AI), NVIDIA Developer, Vercel, AWS ML Blog |
| 뉴스레터·분석 | Latent Space, Interconnects, Import AI, Ahead of AI, Simon Willison |
| AI 보안 | The Hacker News, BleepingComputer, Trail of Bits, Google Security, Wiz, Unit 42 (AI 관련 글만), OWASP GenAI, Embrace The Red |
| 국내 | GeekNews, AI타임스, ZDNet Korea, 바이라인네트워크, 네이버 D2·토스·당근·카카오·LY Corporation 기술 블로그 (AI 글만) |
| 커뮤니티 | Hacker News, Lobsters |
| 연구 | HF Daily Papers, arXiv cs.AI, Ai2, Apple Machine Learning Research, Microsoft Research (AI 글만), CMU ML Blog |
| 오픈소스·모델 | GitHub Trending (일간·주간), Trendshift, HF 트렌딩 모델 |
| 개발 도구·릴리스 | Claude Code, Codex CLI, Ollama, vLLM, Hugging Face Transformers, GitHub Copilot Changelog, JetBrains AI, Model Context Protocol Blog |

- RSS가 있으면 `type: rss` 한 줄로 끝난다 (가장 안정적)
- 없으면 `fetch.py`에 핸들러를 만들고 `HANDLERS`에 등록한다 (현재 HTML 스크래핑: GitHub Trending, Trendshift, Anthropic, Meta AI)
- `keywords: [ai]`로 AI 관련 글만 거를 수 있다 (영문은 단어 단위 매칭). 보안 매체는 더 엄격한 `[ai-security]`
- GitHub 릴리스는 `type: github_releases` + `repo`. 기본은 주요 버전(x.y.0)만, `tag_prefix`로 태그를 거른다
- 소스를 잠시 끄려면 `enabled: false`
