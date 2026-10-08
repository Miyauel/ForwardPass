import { defineCollection } from "astro:content";
import { z } from "astro/zod";
import { glob } from "astro/loaders";
import type { ImageMetadata } from "astro";
import config from "@/config";

// 콘텐츠는 앱 바깥(루트 content/)에 있다. 프레임워크/테마를 바꿔도 데이터는 그대로.
export const BLOG_PATH = "../../content/news";

// 발행 시각: 매일 07:00 KST
const PUBLISH_HOUR_OFFSET_MS = 2 * 60 * 60 * 1000; // KST 자정 기준 UTC 00:00 → 전날 22:00 UTC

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
    })
    .transform(d => ({
      title: d.title,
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
    })),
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

export const collections = { posts, pages };
