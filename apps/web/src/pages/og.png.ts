import type { APIRoute } from "astro";
import { renderOgCard } from "@/utils/ogCard";
import config from "@/config";

export const GET: APIRoute = async () =>
  renderOgCard({
    eyebrow: "DAILY AI BRIEFING",
    title: "매일 아침 AI 브리핑",
    subtitle: "새 모델·서비스·연구·업계 소식을 매일 아침 짧게 정리합니다.",
    footerLeft: new URL(config.site.url).hostname,
  });
