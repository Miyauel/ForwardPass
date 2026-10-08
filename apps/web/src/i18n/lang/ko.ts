import type { UIStrings } from "../types";

export default {
  nav: {
    home: "홈",
    posts: "브리핑",
    tags: "태그",
    about: "소개",
    archives: "아카이브",
    search: "검색",
  },
  post: {
    publishedAt: "발행",
    updatedAt: "수정",
    sharePostIntro: "공유하기:",
    sharePostOn: "{{platform}}에 공유",
    sharePostViaEmail: "이메일로 공유",
    tagLabel: "태그",
    backToTop: "맨 위로",
    goBack: "뒤로",
    editPage: "페이지 수정",
    previousPost: "이전 브리핑",
    nextPost: "다음 브리핑",
  },
  pagination: {
    prev: "이전",
    next: "다음",
    page: "페이지",
  },
  home: {
    socialLinks: "소셜 링크",
    featured: "추천",
    recentPosts: "최근 브리핑",
    allPosts: "지난 브리핑 전체 보기",
  },
  footer: {
    copyright: "Copyright",
    allRightsReserved: "All rights reserved.",
  },
  pages: {
    tagTitle: "태그",
    tagDesc: "이 태그가 붙은 브리핑",

    tagsTitle: "태그",
    tagsDesc: "브리핑에 쓰인 모든 태그",

    postsTitle: "브리핑",
    postsDesc: "지금까지 발행된 모든 AI 브리핑",

    archivesTitle: "아카이브",
    archivesDesc: "월별로 정리한 지난 브리핑",

    searchTitle: "검색",
    searchDesc: "브리핑과 소식 검색",
  },
  a11y: {
    skipToContent: "본문으로 건너뛰기",
    openMenu: "메뉴 열기",
    closeMenu: "메뉴 닫기",
    toggleTheme: "테마 전환",
    searchPlaceholder: "검색어를 입력하세요",
    noResults: "검색 결과가 없습니다",
    goToPreviousPage: "이전 페이지로",
    goToNextPage: "다음 페이지로",
  },
  notFound: {
    title: "404 Not Found",
    message: "페이지를 찾을 수 없습니다",
    goHome: "홈으로 돌아가기",
  },
} satisfies UIStrings;
