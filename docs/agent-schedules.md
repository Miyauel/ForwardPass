# 에이전트 예약 실행 (Claude · Codex)

매일 06:43(보조 07:43)에 예약된 자체 크롤링(GitHub Actions)이 기본 다이제스트를 만들고,
Claude 와 Codex 는 **여유가 있을 때** 정해진 시각에 빠진 소식을 보탠다.
둘 다 선택 사항이라 하나만 켜도, 둘 다 꺼도 된다.

```
06:43  crawler  (GitHub Actions, 필수)  → 기본 항목 (07:43 보조 실행)
08:07  claude   (Claude Code 예약 실행)  → 항목 보탬, 중복 자동 제외
09:07  codex    (Codex 예약 작업)        → 항목 보탬, 중복 자동 제외
```

모두 예약 시각이다. GitHub 예약 실행은 몇 시간씩 늦게 시작하기도 해서(2026-10-09·10 모두 10시대에 실행)
크롤링이 에이전트보다 늦게 올 수 있다. 아래 '실패해도 괜찮은 이유' 처럼 순서가 바뀌어도 동작한다.

절차는 [AGENTS.md](../AGENTS.md) 의 "오늘 다이제스트에 보태줘" 에 있고, 두 에이전트 모두 이 파일을 읽는다.
(Claude 는 `CLAUDE.md` → `@AGENTS.md` 로, Codex 는 `AGENTS.md` 를 직접)

## 공통 프롬프트

`<by>` 만 `claude` 또는 `codex` 로 바꿔 쓴다.

```text
ForwardPass 오늘(KST) 다이제스트에 항목을 보탠다. 작성 주체는 <by> 이다.
AGENTS.md 의 "오늘 다이제스트에 보태줘" 절차를 그대로 따른다.

- git pull 로 최신 상태에서 시작한다.
- npm run recent 로 오늘 이미 다룬 항목을 먼저 확인하고, 같은 소식은 URL 이 달라도 고르지 않는다.
- 보탤 가치가 있는 항목이 없으면 아무것도 커밋하지 않고 "보탤 항목 없음"으로 보고한다.
- AGENTS.md '중요도 기준'으로 4점 이상인 소식만, 최대 6개. 없으면 0개도 괜찮다.
  같은 점수라면 이미 있는 항목에 없는 영역(연구, 오픈소스, 국내 소식 등)을 우선한다.
- 각 항목에 AGENTS.md '상세 작성 기준'에 따라 detail 을 쓴다 (npm run article 로 원문 확인).
  오늘 이미 있지만 상세가 없는 항목에도 detail 을 붙인다.
- npm run merge -- --by <by> --file /tmp/<by>.json → npm run images → npm run validate 가 통과해야 한다.
- content/raw/<오늘>.json, content/news/<오늘>.md, content/items/<오늘>/ 만 커밋하고, git pull --rebase 후 main 에 push 한다.
  메시지: "content: digest <오늘> (<by>)"
- 마지막에 추가 수, 중복으로 빠진 수, 실패한 소스를 한 줄씩 보고한다.
```

## Claude Code 예약 실행

1. 저장소를 GitHub 에 올리고 claude.ai/code 에 GitHub 을 연결한다
2. **클라우드 환경의 네트워크 접근을 `Full` 로 바꾼다**
   기본값(Trusted)은 npm·PyPI·GitHub 등만 허용해서 뉴스 사이트 수집·원문 확인이 막힌다
3. Claude Code 에서 `/schedule` → 매일 08:07, 이 저장소, 위 프롬프트(`<by>` = `claude`)
4. 처음 한 번은 **Run now** 로 결과를 확인한다

- 예약 실행은 기본적으로 `claude/*` 브랜치에 push 한다. 프롬프트에서 main 을 지정했고,
  GitHub 브랜치 보호 규칙이 main push 를 막고 있지 않아야 한다
- 사용량은 구독 한도에서 차감된다

## Codex 예약 작업

Codex 클라우드 작업의 예약 기능으로 매일 09:07, 이 저장소, 위 프롬프트(`<by>` = `codex`).
Codex 환경에도 인터넷 접근과 main push 권한이 필요하다.
(예약 기능의 이름·설정 위치는 사용하는 Codex 버전에서 확인)

## 실패해도 괜찮은 이유

- 에이전트가 실패하거나 한도에 걸려도 자체 크롤링은 따로 돌아 그날 다이제스트는 발행된다
- 순서가 바뀌어도 동작한다. 크롤링이 늦거나 실패한 날엔 먼저 온 에이전트가 다이제스트를 새로 만든다
  (이때는 headline/summary 를 반드시 넣는다). 늦게 온 크롤링은 헤드라인을 유지하고 빠진 소식만 보탠다
