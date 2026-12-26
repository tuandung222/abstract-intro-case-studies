// Mỗi thuật ngữ chỉ được chú thích một lần trong mỗi mục, để trang không đầy gạch chấm.
(() => {
  const article = document.querySelector("article");
  if (!article) return;
  const bangThuatNgu = /\/thuat-ngu\/(index\.html)?$/.test(location.pathname);
  let daGap = new Set();
  for (const el of article.querySelectorAll("h2, h3, abbr")) {
    if (el.tagName !== "ABBR") { daGap = new Set(); continue; }
    const tu = el.textContent.toLowerCase().replace(/s$/, "");
    if (bangThuatNgu || daGap.has(tu) || el.closest("h1, h2, h3, a, blockquote, summary, th, .nhan")) {
      el.replaceWith(...el.childNodes);
    } else {
      daGap.add(tu);
    }
  }
})();
