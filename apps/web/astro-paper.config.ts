import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    // 배포 후 실제 도메인으로 교체
    url: "https://forward-pass-theta.vercel.app/",
    title: "ForwardPass",
    description: "매일 아침, 개발자를 위한 AI 브리핑",
    author: "ForwardPass",
    profile: "https://forward-pass-theta.vercel.app/",
    // public/ 에 이 파일이 없으면 자동 생성한 /og.png (pages/og.png.ts 의 ForwardPass 카드)를 쓴다
    ogImage: "default-og.jpg",
    lang: "ko",
    timezone: "Asia/Seoul",
    dir: "ltr",
  },
  posts: {
    perPage: 20,
    perIndex: 7,
    scheduledPostMargin: 15 * 60 * 1000,
  },
  features: {
    lightAndDarkMode: true,
    // 링크 공유 미리보기 이미지 자동 생성 (한글: utils/loadKoreanOgFonts.ts)
    dynamicOgImage: true,
    showArchives: true,
    showBackButton: true,
    editPost: { enabled: false },
    search: "pagefind",
  },
  socials: [],
  shareLinks: [
    { name: "x", url: "https://x.com/intent/post?url=" },
    { name: "facebook", url: "https://www.facebook.com/sharer.php?u=" },
    { name: "telegram", url: "https://t.me/share/url?url=" },
    { name: "mail", url: "mailto:?subject=ForwardPass&body=" },
  ],
});
