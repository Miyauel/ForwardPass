/**
 * 링크 미리보기(OG) 카드 이미지. 사이트와 같은 톤(종이색 바탕 + 테라코타)으로 그린다.
 * 폰트는 npm 의 Pretendard OTF 를 직접 읽어 외부 네트워크 없이 빌드된다.
 */
import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";
import satori from "satori";
import sharp from "sharp";

const require = createRequire(import.meta.url);

const COLORS = {
  background: "#faf9f7",
  foreground: "#1d1c1a",
  subtle: "#57514b",
  muted: "#6b655e",
  accent: "#b3472b",
  border: "#dcd6cf",
};

type FontWeight = 400 | 600 | 700;
type OgFont = { name: string; data: Buffer; weight: FontWeight; style: "normal" };

let fontsPromise: Promise<OgFont[]> | undefined;

function loadFonts(): Promise<OgFont[]> {
  const files: [string, FontWeight][] = [
    ["Regular", 400],
    ["SemiBold", 600],
    ["Bold", 700],
  ];
  fontsPromise ??= Promise.all(
    files.map(async ([name, weight]) => ({
      name: "Pretendard",
      data: await readFile(require.resolve(`pretendard/dist/public/static/Pretendard-${name}.otf`)),
      weight,
      style: "normal" as const,
    }))
  );
  return fontsPromise;
}

type Node = { type: string; props: Record<string, unknown> } | string;

const div = (style: Record<string, unknown>, children?: Node | Node[]): Node => ({
  type: "div",
  props: { style: { display: "flex", ...style }, children },
});

export type OgCardOptions = {
  eyebrow: string;
  title: string;
  subtitle?: string;
  footerLeft: string;
};

export async function renderOgCard({ eyebrow, title, subtitle, footerLeft }: OgCardOptions): Promise<Response> {
  const body: Node[] = [
    div({ alignItems: "center", gap: 14, fontSize: 24, fontWeight: 600, color: COLORS.accent, letterSpacing: 3 }, [
      div({ width: 14, height: 14, borderRadius: 7, background: COLORS.accent }),
      eyebrow,
    ]),
    div({ marginTop: 40, fontSize: 84, fontWeight: 700, letterSpacing: -2.5, lineHeight: 1.1, wordBreak: "keep-all" }, title),
  ];
  if (subtitle) {
    body.push(
      div(
        {
          marginTop: 28,
          fontSize: 40,
          fontWeight: 600,
          color: COLORS.subtle,
          lineHeight: 1.35,
          letterSpacing: -0.5,
          maxHeight: 112,
          overflow: "hidden",
          wordBreak: "keep-all",
        },
        subtitle
      )
    );
  }

  const tree = div(
    {
      width: "100%",
      height: "100%",
      flexDirection: "column",
      justifyContent: "space-between",
      padding: "72px 84px",
      background: COLORS.background,
      color: COLORS.foreground,
      fontFamily: "Pretendard",
    },
    [
      div({ flexDirection: "column" }, body),
      div(
        {
          justifyContent: "space-between",
          alignItems: "center",
          borderTop: `2px solid ${COLORS.border}`,
          paddingTop: 28,
          fontSize: 26,
          color: COLORS.muted,
        },
        [
          footerLeft,
          div({ fontSize: 30, fontWeight: 700, color: COLORS.foreground, letterSpacing: -0.5 }, [
            "ForwardPass",
            div({ color: COLORS.accent }, "."),
          ]),
        ]
      ),
    ]
  );

  // satori 의 타입은 React 요소를 기대하지만 같은 모양의 객체를 그대로 받는다
  const svg = await satori(tree as never, { width: 1200, height: 630, fonts: await loadFonts() });
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return new Response(new Uint8Array(png), { headers: { "Content-Type": "image/png" } });
}
