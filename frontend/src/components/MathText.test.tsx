import { render } from "@testing-library/react";
import katex from "katex";
import { describe, expect, it, vi } from "vitest";
import type { LessonDetail } from "../types";
import { splitLessonContent } from "../utils/lessonParser";
import { MathText } from "./MathText";

describe("MathText security and rendering", () => {
  it("escapes dangerous HTML in block and inline modes", () => {
    const payload = `<script>alert("xss")</script><img src=x onerror=alert('1')> & "q" 's'`;
    const { container: blockContainer } = render(<MathText text={payload} />);
    expect(blockContainer.querySelector("script")).toBeNull();
    expect(blockContainer.querySelector("img")).toBeNull();
    expect(blockContainer.textContent).toContain(`<script>alert("xss")</script>`);
    expect(blockContainer.textContent).toContain(`<img src=x onerror=alert('1')>`);
    expect(blockContainer.textContent).toContain(`& "q" 's'`);

    const { container: inlineContainer } = render(<MathText text={payload} inline />);
    expect(inlineContainer.querySelector("script")).toBeNull();
    expect(inlineContainer.querySelector("img")).toBeNull();
    expect(inlineContainer.textContent).toContain(`& "q" 's'`);
  });

  it("skips math parsing inside inline code spans and escapes fenced code blocks", () => {
    const md = [
      "Use `$x^2$` and `$$y^2$$` literally, plus real math $a+b$.",
      "",
      "```html",
      "<script>window.__pwned = true</script>",
      "```",
    ].join("\n");

    const { container } = render(<MathText text={md} />);
    const inlineCodes = Array.from(container.querySelectorAll("p code")).map(
      (el) => el.textContent
    );
    expect(inlineCodes).toContain("$x^2$");
    expect(inlineCodes).toContain("$$y^2$$");
    expect(container.querySelector(".katex")).not.toBeNull();
    expect(container.querySelector("script")).toBeNull();
    expect(container.querySelector("pre code")?.textContent).toBe(
      "<script>window.__pwned = true</script>"
    );
  });

  it("uses collision-proof sentinel placeholders", () => {
    const fakePlaceholder = "\uE000SD_FB_0_0\uE001 and __MATH_0__ and __CODE_0__";
    const text = `${fakePlaceholder} with $E=mc^2$ and \`code\``;
    const { container } = render(<MathText text={text} />);
    expect(container.textContent).toContain("__MATH_0__");
    expect(container.textContent).toContain("__CODE_0__");
    expect(container.textContent).toContain("\uE000SD_FB_0_0\uE001");
    expect(container.querySelector(".katex")).not.toBeNull();
    expect(container.querySelector("code")?.textContent).toBe("code");
  });

  it("escapes KaTeX catch-block fallback HTML when renderToString throws", () => {
    const spy = vi.spyOn(katex, "renderToString").mockImplementation(() => {
      throw new Error("boom");
    });

    const adversarialTex = `<img src=x onerror=alert('katex')>`;
    const { container } = render(<MathText text={`$${adversarialTex}$`} inline />);
    expect(spy).toHaveBeenCalled();
    expect(container.querySelector("img")).toBeNull();
    expect(container.textContent).toContain(adversarialTex);
  });

  it("passes hardened KaTeX options (trust: false, maxSize, maxExpand) and survives adversarial LaTeX", () => {
    const spy = vi.spyOn(katex, "renderToString");
    const adversarial =
      "$$\\def\\boom{\\boom}\\boom$$\n\n$\\rule{9999em}{9999em}$";

    expect(() => render(<MathText text={adversarial} />)).not.toThrow();
    expect(spy).toHaveBeenCalled();
    for (const call of spy.mock.calls) {
      const opts = call[1];
      expect(opts?.trust).toBe(false);
      expect(opts?.maxSize).toBe(10);
      expect(opts?.maxExpand).toBe(1000);
    }
  });

  it("allows safe markdown diagram images and blocks dangerous image URLs", () => {
    const md = [
      "![Safe diagram](/diagrams/wave.svg)",
      "![Bad js](javascript:alert(1))",
      "![Bad data](data:image/svg+xml,<svg onload=alert(1)>)",
      "![Bad proto](//evil.example/x.svg)",
    ].join("\n\n");

    const { container } = render(<MathText text={md} />);
    const imgs = container.querySelectorAll("img");
    expect(imgs).toHaveLength(1);
    expect(imgs[0].getAttribute("src")).toBe("/diagrams/wave.svg");
  });
});

const UNTRUSTED_COMMANDS = [
  "\\href{javascript:alert(1)}{click}",
  "\\href{https://evil.example}{click}",
  "\\url{javascript:alert(1)}",
  "\\htmlClass{pwned}{x}",
  "\\htmlId{pwned}{x}",
  "\\htmlStyle{color:red}{x}",
  "\\htmlData{pwned=1}{x}",
  "\\includegraphics[height=1em]{https://evil.example/x.png}",
] as const;

type KatexRenderOptions = NonNullable<Parameters<typeof katex.renderToString>[1]>;

function parseHtml(html: string): HTMLElement {
  return new DOMParser().parseFromString(html, "text/html").body;
}

function assertNoUnsafeMathDom(container: HTMLElement): void {
  expect(container.querySelectorAll("a")).toHaveLength(0);
  expect(container.querySelectorAll("img")).toHaveLength(0);
  expect(container.querySelectorAll("script")).toHaveLength(0);
  expect(container.querySelectorAll("svg[onload]")).toHaveLength(0);
  expect(
    container.querySelectorAll("[onerror], [onload], [onclick], [onmouseover], [onfocus]")
  ).toHaveLength(0);
  expect(container.querySelectorAll(".pwned")).toHaveLength(0);
  expect(container.querySelector("#pwned")).toBeNull();
  expect(container.querySelectorAll("[data-pwned]")).toHaveLength(0);

  for (const el of Array.from(container.querySelectorAll("[style]"))) {
    expect(el.getAttribute("style") ?? "").not.toMatch(/color\s*:\s*red/i);
  }
  for (const el of Array.from(container.querySelectorAll("[href], [src]"))) {
    const val = `${el.getAttribute("href") ?? ""} ${el.getAttribute("src") ?? ""}`;
    expect(val).not.toMatch(/javascript:|evil\.example/i);
  }
}

describe("KaTeX 0.19.3 rendering compatibility, trust enforcement, and GHSA-238p-pmpm-9mq7 regression suite", () => {
  it("1. renders standard inline, block, and mixed Vietnamese math with \\text{đáy}", () => {
    const inlineRender = render(
      <MathText text="Định lý Pythagoras: $a^2 + b^2 = c^2$ với cạnh huyền $c$." inline />
    );
    expect(inlineRender.container.querySelectorAll(".katex")).toHaveLength(2);
    expect(inlineRender.container.querySelectorAll(".katex-display")).toHaveLength(0);
    expect(inlineRender.container.querySelectorAll(".katex-error")).toHaveLength(0);
    expect(inlineRender.container.textContent).toContain("Định lý Pythagoras:");

    const blockRender = render(<MathText text="$$E = mc^2$$" />);
    expect(blockRender.container.querySelectorAll(".katex")).toHaveLength(1);
    expect(blockRender.container.querySelectorAll(".katex-display")).toHaveLength(1);
    expect(blockRender.container.querySelectorAll(".katex-error")).toHaveLength(0);

    const mixedVi = [
      "Thể tích khối chóp có diện tích $S_{\\text{đáy}} = 12\\text{ cm}^2$ và chiều cao $h = 5\\text{ cm}$:",
      "",
      "$$V = \\frac{1}{3} S_{\\text{đáy}} \\cdot h = 20\\text{ cm}^3$$",
    ].join("\n");
    const mixedRender = render(<MathText text={mixedVi} />);
    expect(mixedRender.container.querySelectorAll(".katex")).toHaveLength(3);
    expect(mixedRender.container.querySelectorAll(".katex-display")).toHaveLength(1);
    expect(mixedRender.container.querySelectorAll(".katex-error")).toHaveLength(0);
    expect(mixedRender.container.textContent).toContain("đáy");
  });

  it("2. renders core STEM constructs (fractions, roots, integrals, limits, matrices, cases, aligned)", () => {
    const constructs = [
      "\\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}",
      "\\sqrt[3]{x^2 + 1}",
      "\\int_{0}^{\\pi} \\sin(x)\\,dx = 2",
      "\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1",
      "\\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}",
      "\\begin{bmatrix} a & b \\\\ c & d \\end{bmatrix}",
      "f(x) = \\begin{cases} x^2 & x \\ge 0 \\\\ -x & x < 0 \\end{cases}",
      "\\begin{aligned} a &= b + c \\\\ d &= e + f \\end{aligned}",
    ];
    const md = constructs.map((tex) => `$$${tex}$$`).join("\n\n");
    const { container } = render(<MathText text={md} />);

    expect(container.querySelectorAll(".katex")).toHaveLength(constructs.length);
    expect(container.querySelectorAll(".katex-display")).toHaveLength(constructs.length);
    expect(container.querySelectorAll(".katex-error")).toHaveLength(0);
    expect(container.querySelectorAll(".katex-html")).toHaveLength(constructs.length);
    expect(container.querySelectorAll("math")).toHaveLength(constructs.length);
  });

  it("3. handles malformed LaTeX safely alongside valid sibling formulas", () => {
    const md = [
      "Bad fraction: $\\frac{1}{$",
      "",
      "$$\\begin{pmatrix} 1 & 2$$",
      "",
      "Script in root: $\\sqrt{<script>alert(1)</script>}$",
      "",
      "Unknown command: $\\unknownCommand{x}$",
      "",
      "Valid sibling: $x+1$",
    ].join("\n");

    let renderedContainer: HTMLElement | null = null;
    expect(() => {
      renderedContainer = render(<MathText text={md} />).container;
    }).not.toThrow();
    expect(renderedContainer).not.toBeNull();
    const container = renderedContainer!;

    // Syntax errors emit .katex-error; undefined commands render in error color (#cc0000) under throwOnError: false.
    expect(container.querySelectorAll(".katex-error")).toHaveLength(2);
    expect(container.querySelector('[mathcolor="#cc0000"]')?.textContent).toBe(
      "\\unknownCommand"
    );
    const annotations = Array.from(container.querySelectorAll("annotation")).map(
      (el) => el.textContent
    );
    expect(annotations).toContain("x+1");
    expect(container.querySelectorAll(".katex").length).toBeGreaterThanOrEqual(1);
    expect(container.querySelector("script")).toBeNull();
    expect(container.querySelector("img")).toBeNull();
    expect(container.querySelector("[onerror]")).toBeNull();
  });

  it("4. enforces trust: false for all dangerous commands in inline and block modes", () => {
    for (const [idx, cmd] of UNTRUSTED_COMMANDS.entries()) {
      const inlineRender = render(
        <MathText text={`trust-inline-${idx}: $${cmd}$`} inline />
      );
      expect(inlineRender.container.querySelectorAll(".katex")).toHaveLength(1);
      expect(inlineRender.container.querySelectorAll(".katex-error")).toHaveLength(0);
      assertNoUnsafeMathDom(inlineRender.container);

      const blockRender = render(
        <MathText text={`trust-block-${idx}:\n\n$$${cmd}$$`} />
      );
      expect(blockRender.container.querySelectorAll(".katex")).toHaveLength(1);
      expect(blockRender.container.querySelectorAll(".katex-error")).toHaveLength(0);
      assertNoUnsafeMathDom(blockRender.container);
    }
  });

  describe("5. blocks GHSA-238p-pmpm-9mq7 prototype pollution bypass vectors", () => {
    it("Vector A: ignores polluted Object.prototype.processor in MathText and direct katex.renderToString", () => {
      const proto = Object.prototype as Record<string, unknown>;
      proto.processor = () => true;
      try {
        for (const [idx, cmd] of UNTRUSTED_COMMANDS.entries()) {
          const inlineRes = render(
            <MathText text={`vecA-inline-uncached-${idx}: $${cmd}$`} inline />
          );
          expect(inlineRes.container.querySelectorAll(".katex")).toHaveLength(1);
          expect(inlineRes.container.querySelectorAll(".katex-error")).toHaveLength(0);
          assertNoUnsafeMathDom(inlineRes.container);

          const blockRes = render(
            <MathText text={`vecA-block-uncached-${idx}:\n\n$$${cmd}$$`} />
          );
          expect(blockRes.container.querySelectorAll(".katex")).toHaveLength(1);
          expect(blockRes.container.querySelectorAll(".katex-error")).toHaveLength(0);
          assertNoUnsafeMathDom(blockRes.container);

          const directHtml = katex.renderToString(cmd, {
            trust: false,
            strict: false,
            throwOnError: false,
          });
          const directBody = parseHtml(directHtml);
          expect(directBody.querySelectorAll(".katex")).toHaveLength(1);
          expect(directBody.querySelectorAll(".katex-error")).toHaveLength(0);
          assertNoUnsafeMathDom(directBody);
        }
      } finally {
        delete proto.processor;
      }
    });

    it("Vector B: ignores polluted Object.prototype.trust for omitted and explicit trust: false", () => {
      const proto = Object.prototype as Record<string, unknown>;
      proto.trust = true;
      try {
        const mtRes = render(
          <MathText
            text="vecB-mt-uncached: $\href{javascript:alert(1)}{vecB-link}$ and $\includegraphics[height=1em]{https://evil.example/vecB.png}$"
            inline
          />
        );
        expect(mtRes.container.querySelectorAll(".katex")).toHaveLength(2);
        expect(mtRes.container.querySelectorAll(".katex-error")).toHaveLength(0);
        assertNoUnsafeMathDom(mtRes.container);

        for (const cmd of [
          "\\href{javascript:alert(1)}{vecB-direct}",
          "\\includegraphics[height=1em]{https://evil.example/vecB-direct.png}",
        ]) {
          const omittedBody = parseHtml(katex.renderToString(cmd, { throwOnError: false }));
          expect(omittedBody.querySelectorAll(".katex")).toHaveLength(1);
          assertNoUnsafeMathDom(omittedBody);

          const explicitBody = parseHtml(
            katex.renderToString(cmd, { trust: false, throwOnError: false })
          );
          expect(explicitBody.querySelectorAll(".katex")).toHaveLength(1);
          assertNoUnsafeMathDom(explicitBody);
        }
      } finally {
        delete proto.trust;
      }
    });

    it("Vector C: handles polluted Object.prototype.default safely without crashing or granting trust", () => {
      const proto = Object.prototype as Record<string, unknown>;
      proto.default = true;
      try {
        let mtContainer: HTMLElement | null = null;
        expect(() => {
          mtContainer = render(
            <MathText text="vecC-mt-uncached: $x^2 + 3x + 2 = 0$ and $\href{javascript:alert(1)}{vecC-click}$" />
          ).container;
        }).not.toThrow();
        expect(mtContainer!.querySelectorAll(".katex")).toHaveLength(2);
        expect(mtContainer!.querySelectorAll(".katex-error")).toHaveLength(0);
        assertNoUnsafeMathDom(mtContainer!);

        const mathBody = parseHtml(
          katex.renderToString("x^2 + 7", {
            trust: false,
            strict: false,
            throwOnError: false,
          })
        );
        expect(mathBody.querySelectorAll(".katex")).toHaveLength(1);
        expect(mathBody.querySelectorAll(".katex-error")).toHaveLength(0);
        assertNoUnsafeMathDom(mathBody);

        const hrefBody = parseHtml(
          katex.renderToString("\\href{javascript:alert(1)}{vecC-direct}", {
            trust: false,
            strict: false,
            throwOnError: false,
          })
        );
        expect(hrefBody.querySelectorAll(".katex")).toHaveLength(1);
        expect(hrefBody.querySelectorAll(".katex-error")).toHaveLength(0);
        assertNoUnsafeMathDom(hrefBody);
      } finally {
        delete proto.default;
      }
    });

    it("Vector D: ignores trust and processor inherited from options object prototype", () => {
      const inheritedOptions = Object.assign(
        Object.create({ trust: true, processor: () => true }) as object,
        { throwOnError: false }
      ) as KatexRenderOptions;

      for (const cmd of [
        "\\href{javascript:alert(1)}{vecD-click}",
        "\\url{javascript:alert(1)}",
        "\\includegraphics[height=1em]{https://evil.example/vecD.png}",
      ]) {
        const body = parseHtml(katex.renderToString(cmd, inheritedOptions));
        expect(body.querySelectorAll(".katex")).toHaveLength(1);
        assertNoUnsafeMathDom(body);
      }
    });

    it("Vector E: does not expand macros polluted onto Object.prototype", () => {
      const proto = Object.prototype as Record<string, unknown>;
      proto["\\pollutedmacro"] = { tokens: [], numArgs: 0 };
      proto["\\pollutedstrmacro"] = "POLLUTED_MACRO_EXPANDED";
      try {
        const mtRes = render(
          <MathText text="vecE-macro-uncached: $\pollutedmacro$ and $\pollutedstrmacro$" />
        );
        expect(mtRes.container.textContent).not.toContain("POLLUTED_MACRO_EXPANDED");
        expect(mtRes.container.querySelectorAll(".katex-error")).toHaveLength(2);
        assertNoUnsafeMathDom(mtRes.container);

        const directBody = parseHtml(
          katex.renderToString("\\pollutedstrmacro", {
            trust: false,
            strict: false,
            throwOnError: false,
          })
        );
        expect(directBody.textContent).not.toContain("POLLUTED_MACRO_EXPANDED");
        expect(directBody.querySelectorAll(".katex-error")).toHaveLength(1);
        assertNoUnsafeMathDom(directBody);
      } finally {
        delete proto["\\pollutedmacro"];
        delete proto["\\pollutedstrmacro"];
      }
    });
  });

  it("6. neutralizes combined XSS payloads across markdown constructs and validates image/lightbox URLs", () => {
    const md = [
      "### 1. Tiêu đề <script>window.__xss=1</script> với $a + b$",
      "",
      "> **[Bẫy]:** <svg onload=alert(1)> và $x + 1$",
      "> <img src=x onerror=alert(1)> javascript:alert(1)",
      "",
      "| Cột $a$ | Nội dung |",
      "| --- | --- |",
      "| $|x|$ | <script>window.__xss=1</script> <svg onload=alert(1)> |",
      "",
      "- <img src=x onerror=alert(1)> mục $y = 2$",
      "1. javascript:alert(1) và <script>window.__xss=1</script>",
      "",
      "![<img src=x onerror=alert(1)> Sơ đồ sóng](/diagrams/wave.svg)",
      "![Tải lên hợp lệ](/uploads/chart.png)",
      "![HTTPS hợp lệ](https://cdn.example.com/fig.png)",
      "![Bad js](javascript:alert(1))",
      "![Bad data](data:image/svg+xml,<svg onload=alert(1)>)",
      "![Bad proto](//evil.example/a.svg)",
      "![Bad creds](https://user:pass@evil.example/a.png)",
      "![Bad traversal](/diagrams/../secret.svg)",
      "",
      "```html",
      "<script>window.__xss=1</script>",
      "```",
      "",
      "Inline math XSS: $a + <svg onload=alert(1)>$",
    ].join("\n");

    const { container } = render(<MathText text={md} />);

    expect(container.querySelectorAll("script")).toHaveLength(0);
    expect(container.querySelectorAll("svg[onload]")).toHaveLength(0);
    expect(container.querySelectorAll("img[onerror]")).toHaveLength(0);
    expect(container.querySelectorAll("[onclick]")).toHaveLength(0);
    expect(container.querySelectorAll('a[href^="javascript:"]')).toHaveLength(0);
    expect((window as unknown as Record<string, unknown>).__xss).toBeUndefined();

    const imgs = Array.from(container.querySelectorAll("img"));
    expect(imgs).toHaveLength(3);
    const imgSrcs = imgs.map((img) => img.getAttribute("src") ?? "");
    expect(imgSrcs[0]).toBe("/diagrams/wave.svg");
    expect(imgSrcs[1]).toMatch(/\/uploads\/chart\.png$/);
    expect(imgSrcs[2]).toBe("https://cdn.example.com/fig.png");
    for (const src of imgSrcs) {
      expect(src).toMatch(/^(?:\/diagrams\/|\/uploads\/|https?:\/\/)/);
      expect(src).not.toMatch(/javascript:|data:|\/\/evil\.example|user:pass|\.\./i);
    }

    const lightboxNodes = Array.from(container.querySelectorAll("[data-lightbox-src]"));
    expect(lightboxNodes.length).toBeGreaterThanOrEqual(3);
    for (const node of lightboxNodes) {
      const lbSrc = node.getAttribute("data-lightbox-src") ?? "";
      expect(lbSrc).toMatch(/^(?:\/diagrams\/|\/uploads\/|https?:\/\/)/);
      expect(lbSrc).not.toMatch(/javascript:|data:|\/\/evil\.example|user:pass|\.\./i);
    }
  });

  it("7. preserves lessonParser, AI output preview, and community comment flows", () => {
    const lessonFixture: LessonDetail = {
      id: "math-11-test-volume",
      subject_id: "math",
      grade: 11,
      book_series: "KNTT",
      chapter: "Chương 1",
      title: "Thể tích khối chóp",
      summary: "Ôn tập thể tích khối chóp và giá trị tuyệt đối",
      has_lab: false,
      sim_type: "none",
      sim_config: {},
      theory_markdown: [
        "### 1. Lý thuyết",
        "",
        "> **[Công thức trọng tâm]**",
        "> Thể tích khối chóp có đáy $S_{\\text{đáy}}$ và chiều cao $h$:",
        "",
        "Thể tích khối chóp:",
        "$$V = \\frac{1}{3} S_{\\text{đáy}} \\cdot h$$",
        "",
        "| Đại lượng | Biểu thức |",
        "| --- | --- |",
        "| Giá trị tuyệt đối | $|x|$ |",
        "",
        "![Sơ đồ](/diagrams/wave.svg)",
      ].join("\n"),
      is_completed: false,
      exercises: [],
      quiz_questions: [],
      resources: [],
      quiz_attempts: [],
    };

    const splitData = splitLessonContent(lessonFixture);
    expect(splitData.formulaHighlights.length).toBeGreaterThanOrEqual(1);
    expect(splitData.formulaHighlights[0].tex).toBe(
      "V = \\frac{1}{3} S_{\\text{đáy}} \\cdot h"
    );

    const theoryRender = render(<MathText text={splitData.studentTheoryMarkdown} />);
    expect(theoryRender.container.querySelector(".katex")).not.toBeNull();
    expect(theoryRender.container.querySelector(".katex-display")).not.toBeNull();
    expect(theoryRender.container.querySelector("table")).not.toBeNull();
    expect(theoryRender.container.querySelector("table td .katex")).not.toBeNull();
    expect(theoryRender.container.querySelector("blockquote")).not.toBeNull();
    expect(
      theoryRender.container.querySelector('figure img[src="/diagrams/wave.svg"]')
    ).not.toBeNull();
    expect(theoryRender.container.querySelectorAll(".katex-error")).toHaveLength(0);

    const highlightRender = render(
      <MathText text={`$$${splitData.formulaHighlights[0].tex}$$`} />
    );
    expect(highlightRender.container.querySelector(".katex-display")).not.toBeNull();
    expect(highlightRender.container.querySelectorAll(".katex-error")).toHaveLength(0);

    // Simulated SplitExamBuilderView AI-extracted draft markdown
    const aiExamDraft = [
      "**Câu 1:** Tính diện tích hình phẳng giới hạn bởi $y = x^2$ và $y = 4$.",
      "",
      "$$S = \\int_{-2}^{2} (4 - x^2)\\,dx = \\frac{32}{3}\\text{ cm}^2$$",
    ].join("\n");
    const aiExamRender = render(<MathText text={aiExamDraft} />);
    expect(aiExamRender.container.querySelectorAll(".katex")).toHaveLength(3);
    expect(aiExamRender.container.querySelectorAll(".katex-display")).toHaveLength(1);
    expect(aiExamRender.container.querySelectorAll(".katex-error")).toHaveLength(0);

    // Simulated Geometry3DLab steps_latex output
    const geometryStep =
      "$$\\text{Thể tích } V = \\frac{1}{3} \\cdot \\sqrt{a^2 + b^2} \\cdot h$$";
    const geoRender = render(<MathText text={geometryStep} />);
    expect(geoRender.container.querySelector(".katex-display")).not.toBeNull();
    expect(geoRender.container.querySelectorAll(".katex-error")).toHaveLength(0);

    // Simulated CommunityMarketplaceView comment with mixed math + hostile HTML
    const communityComment =
      "Mình ra $f(x) = \\frac{x+1}{x-1}$ và $\\href{javascript:alert(1)}{spam}$ <script>alert(1)</script><img src=x onerror=alert(1)>";
    const commentRender = render(<MathText text={communityComment} />);
    expect(commentRender.container.querySelectorAll(".katex")).toHaveLength(2);
    expect(commentRender.container.querySelectorAll(".katex-error")).toHaveLength(0);
    assertNoUnsafeMathDom(commentRender.container);
  });
});
