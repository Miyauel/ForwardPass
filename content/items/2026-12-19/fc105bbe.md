---
title: 코딩 에이전트 기반 모션 디자인 제작 도구 'cinetic' 공개
date: '2026-12-19'
url: https://github.com/Leonxlnx/cinetic
source: GitHub Trending
summary: 코딩 에이전트의 지휘 아래 코드 기반의 시네마틱 런칭 필름과 모션 디자인을 제작할 수 있는 오픈소스 프로젝트 'cinetic'이 깃허브
  트렌딩에 올랐습니다.
tags:
- github
- coding agent
- motion design
by: crawler/gemini/gemini-flash-lite-latest
detailBy: crawler/groq/openai/gpt-oss-120b
image: https://opengraph.githubassets.com/d4f9a07facf7cdc756b940b87440aa4a1bba1ee97052f9c8150d0e52dab250d8/Leonxlnx/cinetic
---

## 핵심 내용
- Cinetic v3는 코딩 에이전트를 위한 모션 디자인 스킬이며, 스크립트 작성·아트워크 애니메이션·음악 편집·내보내기 검증을 자동화한다.
- 설치는 `npx skills add Leonxlnx/cinetic --skill cinetic-studio` 명령이나 ZIP/.skill 파일 복사 등 두 가지 방법으로 가능하고, 플러그인에는 Studio와 Cinetic 2 Remotion 키트가 포함된다.
- Codex CLI와 Claude Code 모두 `Leonxlnx/cinetic` 플러그인을 마켓플레이스에 추가하고 `cinetic@cinetic`을 설치하는 명령을 제공한다.
- 로컬 도구는 Python 3.10+와 FFmpeg(libx264, ffprobe)를 요구하며, `numpy scipy skia-python uharfbuzz opencv-python-headless` 패키지를 설치한다.
- 기본 출력 사양은 1920 × 1080 해상도, 60 fps이며, 크기·길이는 브리프에서 지정할 수 있다.

## 주요 수치
**기본 출력 사양**

| 항목 | 값 |
|---|---|
| 해상도 | 1920 × 1080 |
| 프레임 레이트 | 60 fps |

**Creative decision 표**

| Creative decision | What Studio gives the agent |
|---|---|
| What should move first? | Launch direction and a timed script rehearsal |
| What stays in place through a cut? | Lettering and motion with measured baselines, outlines and spacing |
| How can one shot become another? | Eight compositing effects with runnable examples, masks and timing |
| Which score works with the picture? | A local listening room for matching levels, switching tracks and checking effects alone |
| Where does the edit slow down? | Pace review, side‑by‑side playback and export checks |

## 왜 중요한가
Cinetic은 코딩 에이전트가 영화 수준의 런칭 필름을 코드와 함께 생성·수정할 수 있게 해, 디자이너와 개발자 간의 작업 경계를 낮춘다. 오픈소스로 공개돼 커뮤니티가 자유롭게 확장·맞춤화할 수 있다.
