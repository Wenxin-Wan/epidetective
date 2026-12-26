// The site's header, beta strip and footer, as build_site.py writes them on every page. This page is written by
// hand, so its menu is kept in step here (see "The menu" in README.md).
(() => {
  const NAV = {
    en: { tools: "Tools", work: "Work and cancer", code: "Code Against Cancer", games: "Games", blog: "Blog", beta: "Beta", about: "About", contact: "Contact", lang: "Language",
      strip: "<b>Beta.</b> Unfinished, and changing. Check anything here against its source before you rely on it. <a href='{base}beta.html'>What beta means</a>",
      tag: "Open tools for reading health evidence.", trust: ["How we check", "How to read evidence", "How to cite", "Report an error"],
      disc: ["EpiDetective publishes tools for reading evidence about whole populations. They show patterns across large groups of people. For anything concerning your own health, speak to a doctor. Each tool lists its own sources.",
        "EpiDetective is a personal project by Wenxin Wan, produced in a personal capacity. It carries no endorsement from the International Agency for Research on Cancer or the World Health Organization, and the views expressed here belong to the author alone. The underlying scientific sources are cited so that anyone can check them independently.",
        "EpiDetective is non-commercial: it sells nothing, shows no advertising and earns no money."], by: "Created by Wenxin Wan" },
    zh: { tools: "工具", work: "工作与癌症", code: "防癌守则", games: "小游戏", blog: "博客", beta: "测试版", about: "关于", contact: "联系", lang: "语言",
      strip: "<b>测试版。</b>尚未完成，仍在修改。使用这里的任何内容之前，请先对照原始出处核实。<a href='{base}beta.html'>什么是测试版</a>",
      tag: "读懂健康证据的公开工具。", trust: ["我们如何核查", "如何读懂证据", "如何引用", "报告错误"],
      disc: ["EpiDetective 发布的工具，用于阅读人群层面的证据。它们呈现的是大规模人群中的规律。任何涉及你个人健康的问题，请咨询医生。每个工具都会标明各自的资料来源。",
        "EpiDetective 是万汶鑫的个人项目，以个人身份创建和维护。本站内容未经国际癌症研究机构（IARC）或世界卫生组织（WHO）审核或背书，所表达的观点仅代表作者个人。所依据的科学来源均已注明并可以独立核查。",
        "EpiDetective 是非商业项目：不出售任何东西，不刊登广告，也不赚钱。"], by: "由万汶鑫创建" },
  };
  const L = NAV[ZH ? "zh" : "en"], base = ZH ? "../zh/" : "../";
  const logo = '<svg class="mark-i" viewBox="0 0 64 64" width="30" height="30" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="13" fill="#22241F"/><g stroke="#F1F0EA" stroke-width="3.2" stroke-linecap="round"><path d="M30 34 16 18M30 34l20-10M30 34l-8 16M30 34l19 13"/></g><g fill="#F1F0EA"><circle cx="16" cy="18" r="5"/><circle cx="50" cy="24" r="4.2"/><circle cx="22" cy="50" r="4.2"/><circle cx="49" cy="47" r="5"/></g><circle cx="30" cy="34" r="7.5" fill="#9E2F23" stroke="#22241F" stroke-width="2.5"/></svg><span class="mark-w">EpiDetective</span>';
  const menu = (here) => `<nav class="menu"><a href="${base}index.html#instruments">${L.tools}</a><a href="${base}work.html">${L.work}</a><a href="../code-against-cancer/${ZH ? "?lang=zh" : ""}">${L.code}</a><a href="${base}games.html">${L.games}</a><a href="${base}blog.html">${L.blog}</a><a href="${base}beta.html"${here ? ' aria-current="true"' : ""}>${L.beta}</a><a href="${base}about.html">${L.about}</a><a href="${base}about.html#contact">${L.contact}</a></nav>`;
  const langs = ZH ? '<a href="?" hreflang="en" data-lang>English</a><span class="lang-cur" aria-current="true">中文</span>'
    : '<span class="lang-cur" aria-current="true">English</span><a href="?lang=zh" hreflang="zh" data-lang>中文</a>';
  document.querySelector("header.top").innerHTML = `<div class="wrap"><a class="mark" href="${base}index.html">${logo}</a><div class="top-right">${menu(true)}<nav class="langs" aria-label="${L.lang}">${langs}</nav></div></div>`;
  document.querySelector(".beta-strip").innerHTML = L.strip.replace("{base}", base);
  document.querySelector("footer").innerHTML = `<div class="wrap"><div class="foot-row"><div><div class="mark">${logo}</div><p class="tag">${L.tag}</p></div>${menu(false)}</div>
    <p class="foot-trust"><a href="${base}how-we-check.html">${L.trust[0]}</a><a href="${base}reading.html">${L.trust[1]}</a><a href="${base}about.html#cite">${L.trust[2]}</a><a href="${base}how-we-check.html#report">${L.trust[3]}</a></p>
    <div class="disc">${L.disc[0]}</div><div class="disc affil">${L.disc[1]}</div><div class="disc affil">${L.disc[2]}</div><div class="foot-bot"><span>${L.by}</span></div></div>`;
  // the other language opens on the same selection
  document.querySelector("[data-lang]").addEventListener("click", (ev) => { ev.currentTarget.hash = location.hash; });
  document.querySelector(".skip").textContent = ZH ? "跳到正文" : "Skip to content";
})();
