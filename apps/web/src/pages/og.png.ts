import type { APIRoute } from "astro";
import { renderOgCard } from "@/utils/ogCard";
import config from "@/config";

export const GET: APIRoute = async () =>
  renderOgCard({
    eyebrow: "DAILY AI BRIEFING",
    title: "개발자를 위한 AI 브리핑",
    subtitle: "새 모델·개발 도구·오픈소스·논문 소식을 매일 아침 7시에 짧게 정리합니다.",
    footerLeft: new URL(config.site.url).hostname,
  });
