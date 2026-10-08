/**
 * 브리핑 본문의 소식별 메타 목록을 한 줄짜리 메타 정보로 바꾼다.
 *
 * 입력 (콘텐츠 계약의 Markdown 목록)
 *   - 출처: [Anthropic](https://...)
 *   - 태그: llm, pricing
 *   - 작성: claude
 *   - [자세히 보기 →](/posts/2026-10-08/abcd1234/)
 *
 * 출력
 *   <div class="story-meta">
 *     <a class="meta-source">Anthropic ↗</a>
 *     <span class="meta-tags"><a class="meta-tag">#llm</a> …</span>
 *     <span class="meta-by">claude</span>
 *     <a class="meta-detail">자세히 보기 →</a>
 *   </div>
 *
 * 데이터 형식은 그대로 두고 화면에서만 바꾼다. 위 라벨로만 이뤄진 목록에만 적용된다.
 */

type HastNode = {
  type: string;
  tagName?: string;
  value?: string;
  properties?: Record<string, unknown>;
  children?: HastNode[];
};

const LABEL_RE = /^(출처|태그|작성):\s*/;
const DETAIL_RE = /^자세히 보기/;

function textOf(node: HastNode): string {
  if (node.type === "text") return node.value ?? "";
  return (node.children ?? []).map(textOf).join("");
}

function findLink(node: HastNode): HastNode | undefined {
  if (node.type === "element" && node.tagName === "a") return node;
  for (const child of node.children ?? []) {
    const found = findLink(child);
    if (found) return found;
  }
  return undefined;
}

function el(tagName: string, className: string, children: HastNode[], props: Record<string, unknown> = {}): HastNode {
  return { type: "element", tagName, properties: { className: className.split(" "), ...props }, children };
}

function text(value: string): HastNode {
  return { type: "text", value };
}

function listItems(node: HastNode): HastNode[] {
  return (node.children ?? []).filter(c => c.type === "element" && c.tagName === "li");
}

function isStoryMeta(node: HastNode): boolean {
  if (node.type !== "element" || node.tagName !== "ul") return false;
  const items = listItems(node).map(li => textOf(li).trim());
  return (
    items.some(t => t.startsWith("출처:")) &&
    items.every(t => LABEL_RE.test(t) || DETAIL_RE.test(t))
  );
}

function toStoryMeta(ul: HastNode): HastNode {
  let source: HastNode | undefined;
  let tags: HastNode | undefined;
  let by: HastNode | undefined;
  let detail: HastNode | undefined;

  for (const li of listItems(ul)) {
    const raw = textOf(li).trim();
    const link = findLink(li);
    if (raw.startsWith("출처:") && link) {
      source = el("a", "meta-source", [text(`${textOf(link)} ↗`)], {
        href: link.properties?.href,
        target: "_blank",
        rel: ["noopener", "noreferrer"],
      });
    } else if (raw.startsWith("태그:")) {
      const names = raw.replace(LABEL_RE, "").split(",").map(t => t.trim()).filter(Boolean);
      tags = el(
        "span",
        "meta-tags",
        names.map(name =>
          el("a", "meta-tag", [text(`#${name}`)], {
            href: `/tags/${name.toLowerCase().replace(/\s+/g, "-")}/`,
          })
        )
      );
    } else if (raw.startsWith("작성:")) {
      by = el("span", "meta-by", [text(raw.replace(LABEL_RE, ""))], { title: "작성 주체" });
    } else if (DETAIL_RE.test(raw) && link) {
      detail = el("a", "meta-detail", [text("자세히 보기 →")], { href: link.properties?.href });
    }
  }

  const parts = [source, tags, by, detail].filter((n): n is HastNode => Boolean(n));
  return el("div", "story-meta", parts);
}

function transform(node: HastNode): void {
  if (!node.children) return;
  node.children = node.children.map(child => (isStoryMeta(child) ? toStoryMeta(child) : child));
  node.children.forEach(transform);
}

export default function rehypeStoryMeta() {
  return (tree: HastNode) => transform(tree);
}
