import { defineCollection } from "astro:content";
import { z } from "astro/zod";
import { glob } from "astro/loaders";
import type { ImageMetadata } from "astro";
import config from "@/config";

// 콘텐츠는 앱 바깥(루트 content/)에 있다. 프레임워크/테마를 바꿔도 데이터는 그대로.
export const BLOG_PATH = "../../content/news";

// 발행 시각: 그 날짜의 00:00 KST (날짜만 의미가 있다)
// 실제 발행은 GitHub 예약 실행 지연에 따라 그날 아침 중 언제든 될 수 있다.
// pubDatetime 이 빌드 시점보다 미래면 AstroPaper 가 예약 글로 보고 숨기므로, 언제 빌드돼도 보이게 자정으로 둔다
const PUBLISH_HOUR_OFFSET_MS = 9 * 60 * 60 * 1000; // 'YYYY-MM-DD' 는 UTC 00:00 으로 읽힌다 → 전날 15:00 UTC = KST 자정

const posts = defineCollection({
  loader: glob({ pattern: "*.md", base: BLOG_PATH }),
  // 입력: AGENTS.md 의 '콘텐츠 계약'
  // 출력: AstroPaper 가 기대하는 필드
  schema: z
    .object({
      title: z.string(),
      date: z.coerce.date(),
      summary: z.string(),
      tags: z.array(z.string()).default([]),
      generator: z.string(),
      itemCount: z.number().int().nonnegative(),
      image: z.string().optional(), // 대표 이미지 (원문 og:image 주소)
    })
    .transform(d => ({
      // 목록·페이지 제목은 날짜로 통일해 '하루치 브리핑'임이 드러나게 한다.
      // 데이터의 title(그날의 헤드라인)은 부제로 쓴다.
      title: `${d.date.getUTCMonth() + 1}월 ${d.date.getUTCDate()}일 AI 브리핑`,
      headline: d.title,
      description: d.summary,
      pubDatetime: new Date(d.date.getTime() - PUBLISH_HOUR_OFFSET_MS),
      modDatetime: null,
      tags: d.tags.length > 0 ? d.tags : ["others"],
      author: config.site.author,
      featured: false,
      draft: false,
      ogImage: undefined as ImageMetadata | string | undefined,
      canonicalURL: undefined as string | undefined,
      hideEditPost: true,
      timezone: "Asia/Seoul",
      generator: d.generator,
      itemCount: d.itemCount,
      image: d.image,
    })),
});

// 항목 상세 (content/items/<날짜>/<id>.md). id 는 "2026-10-08/abcd1234" 형태
const items = defineCollection({
  loader: glob({ pattern: "*/*.md", base: "../../content/items" }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    url: z.url(),
    source: z.string(),
    summary: z.string(),
    tags: z.array(z.string()).default([]),
    by: z.string(),
    detailBy: z.string(),
    image: z.string().optional(),
  }),
});

const pages = defineCollection({
  loader: glob({ pattern: "**/[^_]*.{md,mdx}", base: "./src/content/pages" }),
  schema: z.object({
    title: z.string(),
    description: z.string().optional(),
    ogImage: z.string().optional(),
    canonicalURL: z.string().optional(),
  }),
});

export const collections = { posts, items, pages };
