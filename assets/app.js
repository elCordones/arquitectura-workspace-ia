(function () {
  "use strict";

  // 1. Theme toggle (light / dark persistent). El tema inicial ja l'aplica un script al <head>.
  const root = document.documentElement;
  if (!root.getAttribute("data-theme")) {
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    root.setAttribute("data-theme", localStorage.getItem("aw_theme") || (prefersDark ? "dark" : "light"));
  }

  function syncThemeButton() {
    const btn = document.getElementById("theme-toggle");
    if (!btn) return;
    const isDark = root.getAttribute("data-theme") === "dark";
    btn.setAttribute("aria-pressed", String(isDark));
    const lblDark = btn.dataset.labelDark || "Dark";
    const lblLight = btn.dataset.labelLight || "Light";
    btn.textContent = isDark ? "☀ " + lblLight : "☾ " + lblDark;
  }

  document.addEventListener("click", (e) => {
    const themeBtn = e.target.closest("#theme-toggle");
    if (themeBtn) {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("aw_theme", next);
      syncThemeButton();
      return;
    }

    // 2. Copy prompt buttons
    const copyBtn = e.target.closest("[data-copy-target]");
    if (copyBtn) {
      const targetId = copyBtn.getAttribute("data-copy-target");
      const targetEl = document.getElementById(targetId);
      if (!targetEl) return;
      const text = targetEl.textContent || "";
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => {
          const orig = copyBtn.textContent;
          copyBtn.textContent = copyBtn.dataset.copied || "OK";
          setTimeout(() => { copyBtn.textContent = orig; }, 1600);
        });
      }
      return;
    }

    // 3. Accessible Tabs
    const tabBtn = e.target.closest("[role='tab']");
    if (tabBtn) {
      const bar = tabBtn.closest("[role='tablist']");
      if (!bar) return;
      const tabs = bar.querySelectorAll("[role='tab']");
      tabs.forEach((t) => {
        const selected = t === tabBtn;
        t.setAttribute("aria-selected", String(selected));
        const panelId = t.getAttribute("aria-controls");
        const panel = panelId ? document.getElementById(panelId) : null;
        if (panel) panel.hidden = !selected;
      });
    }
  });

  // 3b. Tabs keyboard navigation (ARIA pattern: fletxes, Inici, Fi) amb tabindex itinerant
  function syncTabIndex(bar) {
    bar.querySelectorAll("[role='tab']").forEach((t) => {
      t.tabIndex = t.getAttribute("aria-selected") === "true" ? 0 : -1;
    });
  }
  document.addEventListener("keydown", (e) => {
    const tab = e.target.closest && e.target.closest("[role='tab']");
    if (!tab) return;
    const bar = tab.closest("[role='tablist']");
    if (!bar) return;
    const tabs = Array.from(bar.querySelectorAll("[role='tab']"));
    const i = tabs.indexOf(tab);
    let next = -1;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") next = (i + 1) % tabs.length;
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") next = (i - 1 + tabs.length) % tabs.length;
    else if (e.key === "Home") next = 0;
    else if (e.key === "End") next = tabs.length - 1;
    if (next < 0) return;
    e.preventDefault();
    tabs[next].focus();
    tabs[next].click();
    syncTabIndex(bar);
  });
  document.addEventListener("click", (e) => {
    const tab = e.target.closest && e.target.closest("[role='tab']");
    const bar = tab && tab.closest("[role='tablist']");
    if (bar) setTimeout(() => syncTabIndex(bar), 0);
  });

  // 4. Interactive 7-question Diagnostic Wizard
  function initDiagnostic() {
    const form = document.getElementById("diag-form");
    const i18nScript = document.getElementById("diag-i18n");
    const resultBox = document.getElementById("diag-result");
    if (!form || !i18nScript || !resultBox) return;

    let T;
    try {
      T = JSON.parse(i18nScript.textContent || "{}");
    } catch (_e) {
      return;
    }

    function evaluate() {
      const fd = new FormData(form);
      const answers = {
        projects: fd.get("q_projects"),
        devices: fd.get("q_devices"),
        privacy: fd.get("q_privacy"),
        agent: fd.get("q_agent"),
        memory: fd.get("q_memory"),
        pain: fd.get("q_pain"),
        server: fd.get("q_server"),
      };
      if (Object.values(answers).some((v) => !v)) return;

      // Determine recommended adoption level (1..4) transparently
      let level = 1;
      if (answers.projects !== "small" || answers.pain === "governance" || answers.memory === "bloated") {
        level = Math.max(level, 2);
      }
      if (answers.devices !== "single" || answers.privacy === "rgpd" || answers.pain === "sync") {
        level = Math.max(level, 3);
      }
      if (answers.devices === "nas" || answers.server !== "none") {
        level = 4;
      }

      const info = T.levels[String(level)];
      const agentLabel = T.agentLabels[answers.agent] || answers.agent;
      const serverLabel = T.serverLabels[answers.server] || answers.server;
      const privacyLabel = T.privacyLabels[answers.privacy] || answers.privacy;

      const customPrompt = T.promptTemplate
        .replace("{LEVEL_NUM}", String(level))
        .replace("{LEVEL_TITLE}", info.title)
        .replace("{AGENT}", agentLabel)
        .replace("{PRIVACY}", privacyLabel)
        .replace("{SERVER}", serverLabel)
        .replace("{KIT_URL}", T.kitUrl)
        .replace("{LLMS_URL}", T.llmsUrl);

      document.getElementById("diag-level-badge").textContent = info.badge;
      document.getElementById("diag-level-title").textContent = info.title;
      document.getElementById("diag-level-summary").textContent = info.summary;

      const adoptUl = document.getElementById("diag-adopt-list");
      adoptUl.innerHTML = info.adopt.map((x) => "<li>" + x + "</li>").join("");

      const skipUl = document.getElementById("diag-skip-list");
      skipUl.innerHTML = info.skip.map((x) => "<li>" + x + "</li>").join("");

      document.getElementById("diag-custom-prompt").textContent = customPrompt;
      resultBox.hidden = false;
      resultBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    form.addEventListener("submit", (ev) => {
      ev.preventDefault();
      evaluate();
    });
    form.addEventListener("change", () => {
      const fd = new FormData(form);
      if (["q_projects", "q_devices", "q_privacy", "q_agent", "q_memory", "q_pain", "q_server"].every((k) => fd.get(k))) {
        evaluate();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    syncThemeButton();
    document.querySelectorAll("[role='tablist']").forEach(syncTabIndex);
    initDiagnostic();
  });
})();
