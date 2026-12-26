import { render } from "@testing-library/react";
import katex from "katex";
import { describe, expect, it, vi } from "vitest";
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
