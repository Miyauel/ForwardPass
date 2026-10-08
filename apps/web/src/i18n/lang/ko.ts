import type { UIStrings } from "../types";

export default {
  nav: {
    home: "홈",
    posts: "다이제스트",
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
    previousPost: "이전 다이제스트",
    nextPost: "다음 다이제스트",
  },
  pagination: {
    prev: "이전",
    next: "다음",
    page: "페이지",
  },
  home: {
    socialLinks: "소셜 링크",
    featured: "추천",
    recentPosts: "최근 다이제스트",
    allPosts: "전체 보기",
  },
  footer: {
    copyright: "Copyright",
    allRightsReserved: "All rights reserved.",
  },
  pages: {
    tagTitle: "태그",
    tagDesc: "이 태그가 붙은 다이제스트",

    tagsTitle: "태그",
    tagsDesc: "다이제스트에 쓰인 모든 태그",

    postsTitle: "다이제스트",
    postsDesc: "지금까지 발행된 모든 AI 다이제스트",

    archivesTitle: "아카이브",
    archivesDesc: "월별로 정리한 지난 다이제스트",

    searchTitle: "검색",
    searchDesc: "다이제스트 검색 ...",
  },
  a11y: {
    skipToContent: "본문으로 건너뛰기",
    openMenu: "메뉴 열기",
    closeMenu: "메뉴 닫기",
    toggleTheme: "테마 전환",
    searchPlaceholder: "다이제스트 검색...",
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
