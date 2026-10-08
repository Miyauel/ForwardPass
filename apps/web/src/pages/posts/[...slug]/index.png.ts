import type { APIRoute } from "astro";
import { getCollection } from "astro:content";
import { renderOgCard } from "@/utils/ogCard";
import { getPostSlug } from "@/utils/getPostPaths";
import config from "@/config";

export async function getStaticPaths() {
  if (!config.features.dynamicOgImage) {
    return [];
  }

  const posts = await getCollection("posts").then(p =>
    p.filter(({ data }) => !data.draft && !data.ogImage)
  );

  return posts.map(post => ({
    params: { slug: getPostSlug(post.id, post.filePath) },
    props: post,
  }));
}

export const GET: APIRoute = async ({ props }) => {
  if (!config.features.dynamicOgImage) {
    return new Response(null, { status: 404, statusText: "Not found" });
  }

  return renderOgCard({
    eyebrow: "AI BRIEFING",
    title: props.data.title,
    subtitle: props.data.headline,
    footerLeft: `${props.id} · 소식 ${props.data.itemCount}개`,
  });
};
