// MathJax configuration for pymdownx.arithmatex (generic mode).
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true,
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex",
  },
};

// Re-typeset after instant navigation swaps the page content. The first emission can
// arrive before MathJax has loaded; MathJax's own startup typesets that first page.
if (typeof document$ !== "undefined") {
  document$.subscribe(() => {
    if (!window.MathJax || typeof window.MathJax.typesetPromise !== "function") return;
    MathJax.startup.output.clearCache();
    MathJax.typesetClear();
    MathJax.texReset();
    MathJax.typesetPromise();
  });
}
