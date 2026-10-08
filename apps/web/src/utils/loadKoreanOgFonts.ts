/**
 * OG 이미지(satori)용 한글 폰트.
 * satori 는 woff2 를 읽지 못하므로, Google Fonts 에서 이미지에 들어갈 글자만
 * TTF 로 서브셋해 받아온다 (수 KB). 빌드 시 이미지마다 한 번씩만 호출된다.
 */
const FAMILY = "Noto Sans KR";

async function fetchSubset(text: string, weight: number): Promise<ArrayBuffer> {
  const cssUrl =
    `https://fonts.googleapis.com/css2?family=${encodeURIComponent(FAMILY)}:wght@${weight}` +
    `&text=${encodeURIComponent(text)}`;
  const css = await fetch(cssUrl).then(res => res.text());
  const fontUrl = css.match(/src: url\((.+?)\) format\('(?:opentype|truetype)'\)/)?.[1];
  if (!fontUrl) {
    throw new Error(`Cannot load ${FAMILY} subset for OG image.`);
  }
  return fetch(fontUrl).then(res => res.arrayBuffer());
}

export async function loadKoreanOgFonts(...texts: string[]) {
  const text = Array.from(new Set(texts.join(""))).join("");
  const [regular, bold] = await Promise.all([
    fetchSubset(text, 400),
    fetchSubset(text, 700),
  ]);
  return [
    { name: FAMILY, data: regular, weight: 400 as const, style: "normal" as const },
    { name: FAMILY, data: bold, weight: 700 as const, style: "normal" as const },
  ];
}
