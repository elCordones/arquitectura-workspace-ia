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

  // 5. Hybrid Inline Glossary Popover (Desktop hover + Keyboard focus + Mobile 1st-tap preview)
  function initGlossaryPopover() {
    const dataEl = document.getElementById("gloss-page-data");
    const pop = document.getElementById("gloss-popover");
    if (!dataEl || !pop) return;

    let payload;
    try {
      payload = JSON.parse(dataEl.textContent || "{}");
    } catch (_e) {
      return;
    }
    const terms = payload.terms || {};
    let activeTrigger = null;
    let openTimer = null;
    let closeTimer = null;
    let lastPointerType = "mouse";

    function clearTimers() {
      if (openTimer) { clearTimeout(openTimer); openTimer = null; }
      if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    }

    function positionPopover(trigger) {
      const rect = trigger.getBoundingClientRect();
      const popW = pop.offsetWidth || 320;
      const popH = pop.offsetHeight || 160;
      const pad = 12;
      let left = rect.left;
      if (left + popW > window.innerWidth - pad) {
        left = window.innerWidth - popW - pad;
      }
      left = Math.max(pad, left);

      let top = rect.bottom + 8;
      if (top + popH > window.innerHeight - pad && rect.top - popH - 8 >= pad) {
        top = rect.top - popH - 8;
      }
      top = Math.max(pad, Math.min(top, window.innerHeight - popH - pad));

      pop.style.left = Math.round(left) + "px";
      pop.style.top = Math.round(top) + "px";
    }

    function hidePopover(restoreFocus) {
      clearTimers();
      const prev = activeTrigger;
      if (activeTrigger) {
        activeTrigger.setAttribute("aria-expanded", "false");
        activeTrigger.removeAttribute("aria-describedby");
        activeTrigger = null;
      }
      if (!pop.hidden) {
        try {
          if (typeof pop.hidePopover === "function" && pop.matches(":popover-open")) {
            pop.hidePopover();
          }
        } catch (_e) { /* fallback */ }
        pop.hidden = true;
      }
      if (restoreFocus && prev) {
        prev.focus();
      }
    }

    function showForTrigger(trigger) {
      const gid = trigger.getAttribute("data-gloss");
      const info = gid ? terms[gid] : null;
      if (!info) return;

      clearTimers();
      if (activeTrigger && activeTrigger !== trigger) {
        activeTrigger.setAttribute("aria-expanded", "false");
        activeTrigger.removeAttribute("aria-describedby");
      }

      pop.textContent = "";

      const head = document.createElement("div");
      head.className = "gloss-pop-head";

      const pill = document.createElement("span");
      pill.className = "status-pill level-" + info.level;
      pill.textContent = info.levelLabel;
      head.appendChild(pill);

      const closeBtn = document.createElement("button");
      closeBtn.type = "button";
      closeBtn.className = "gloss-pop-close";
      closeBtn.setAttribute("aria-label", payload.popoverClose || "Close");
      closeBtn.textContent = "×";
      closeBtn.addEventListener("click", () => hidePopover(true));
      head.appendChild(closeBtn);
      pop.appendChild(head);

      const title = document.createElement("strong");
      title.className = "gloss-pop-title";
      title.textContent = info.term;
      pop.appendChild(title);

      const desc = document.createElement("p");
      desc.className = "gloss-pop-short";
      desc.textContent = info.short;
      pop.appendChild(desc);

      const foot = document.createElement("div");
      foot.className = "gloss-pop-foot";
      const link = document.createElement("a");
      link.className = "gloss-pop-more";
      link.href = trigger.getAttribute("href") || ("glossari.html#" + gid);
      link.textContent = payload.popoverLink || "Glossary →";
      foot.appendChild(link);
      pop.appendChild(foot);

      pop.hidden = false;
      try {
        if (typeof pop.showPopover === "function" && !pop.matches(":popover-open")) {
          pop.showPopover();
        }
      } catch (_e) { /* fallback */ }

      activeTrigger = trigger;
      trigger.setAttribute("aria-expanded", "true");
      trigger.setAttribute("aria-describedby", "gloss-popover");
      positionPopover(trigger);
    }

    document.addEventListener("pointerdown", (e) => {
      lastPointerType = e.pointerType || "mouse";
      if (activeTrigger && !pop.contains(e.target) && !e.target.closest("a.gloss-term")) {
        hidePopover(false);
      }
    }, { passive: true });

    document.addEventListener("pointerover", (e) => {
      if (e.pointerType === "touch") return;
      const trigger = e.target.closest && e.target.closest("a.gloss-term");
      if (trigger) {
        clearTimers();
        openTimer = setTimeout(() => showForTrigger(trigger), 120);
        return;
      }
      if (pop.contains(e.target)) {
        if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
      }
    });

    document.addEventListener("pointerout", (e) => {
      if (e.pointerType === "touch") return;
      const trigger = e.target.closest && e.target.closest("a.gloss-term");
      const inPop = pop.contains(e.target);
      if (!trigger && !inPop) return;
      const rel = e.relatedTarget;
      if (rel && (pop.contains(rel) || (rel.closest && rel.closest("a.gloss-term")))) return;
      if (openTimer) { clearTimeout(openTimer); openTimer = null; }
      closeTimer = setTimeout(() => hidePopover(false), 180);
    });

    document.addEventListener("click", (e) => {
      const trigger = e.target.closest && e.target.closest("a.gloss-term");
      if (!trigger) return;
      if (lastPointerType === "touch" && activeTrigger !== trigger) {
        e.preventDefault();
        showForTrigger(trigger);
      }
    });

    document.addEventListener("focusin", (e) => {
      const trigger = e.target.closest && e.target.closest("a.gloss-term");
      if (trigger && trigger.matches(":focus-visible")) {
        showForTrigger(trigger);
      } else if (activeTrigger && !pop.contains(e.target) && !trigger) {
        hidePopover(false);
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && activeTrigger) {
        e.preventDefault();
        hidePopover(true);
      }
    });

    window.addEventListener("scroll", () => {
      if (activeTrigger) positionPopover(activeTrigger);
    }, { passive: true });
    window.addEventListener("resize", () => {
      if (activeTrigger) positionPopover(activeTrigger);
    }, { passive: true });
  }

  // 6. Glossary Page Search & Level/Category Filter
  function initGlossaryFilter() {
    const searchInput = document.getElementById("gloss-search");
    const countEl = document.getElementById("gloss-count");
    const emptyEl = document.getElementById("gloss-empty");
    if (!searchInput || !countEl) return;

    const cards = Array.from(document.querySelectorAll(".gloss-card"));
    const sections = Array.from(document.querySelectorAll(".gloss-cat-section"));
    const levelBtns = Array.from(document.querySelectorAll("[data-filter-level]"));
    const catBtns = Array.from(document.querySelectorAll("[data-filter-cat]"));
    const tpl = countEl.dataset.tpl || "{N} / {TOTAL}";
    const total = cards.length;

    let activeLevel = "all";
    let activeCat = "all";

    function norm(s) {
      return (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
    }

    const index = cards.map((card) => ({
      el: card,
      level: card.dataset.level || "",
      cat: card.dataset.cat || "",
      haystack: norm(card.id + " " + card.textContent),
    }));

    function applyFilter() {
      const q = norm(searchInput.value.trim());
      let visible = 0;

      index.forEach((item) => {
        const okLevel = activeLevel === "all" || item.level === activeLevel;
        const okCat = activeCat === "all" || item.cat === activeCat;
        const okQuery = !q || item.haystack.includes(q);
        const show = okLevel && okCat && okQuery;
        item.el.hidden = !show;
        if (show) visible += 1;
      });

      sections.forEach((sec) => {
        const hasVisible = sec.querySelector(".gloss-card:not([hidden])") !== null;
        sec.hidden = !hasVisible;
      });

      countEl.textContent = tpl.replace("{N}", String(visible)).replace("{TOTAL}", String(total));
      if (emptyEl) emptyEl.hidden = visible > 0;
    }

    function setPressed(btns, activeBtn) {
      btns.forEach((b) => b.setAttribute("aria-pressed", String(b === activeBtn)));
    }

    levelBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeLevel = btn.dataset.filterLevel || "all";
        setPressed(levelBtns, btn);
        applyFilter();
      });
    });

    catBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCat = btn.dataset.filterCat || "all";
        setPressed(catBtns, btn);
        applyFilter();
      });
    });

    searchInput.addEventListener("input", applyFilter);

    // Si s'arriba a un #terme amb filtres actius, assegura que la targeta sigui visible.
    function ensureHashVisible() {
      const hash = (window.location.hash || "").slice(1);
      if (!hash) return;
      const target = document.getElementById(hash);
      if (target && target.classList.contains("gloss-card") && target.hidden) {
        activeLevel = "all";
        activeCat = "all";
        searchInput.value = "";
        setPressed(levelBtns, levelBtns[0]);
        setPressed(catBtns, catBtns[0]);
        applyFilter();
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }
    window.addEventListener("hashchange", ensureHashVisible);
    ensureHashVisible();
  }

  // 7. Grouped Top Navigation Dropdowns & Mobile <dialog> Drawer
  function initNavigation() {
    const dropdowns = Array.from(document.querySelectorAll("details.nav-dropdown"));

    if (dropdowns.length > 0) {
      document.addEventListener("click", (e) => {
        dropdowns.forEach((d) => {
          if (d.open && !d.contains(e.target)) {
            d.open = false;
          }
        });
      });

      document.addEventListener("keydown", (e) => {
        const openDrop = dropdowns.find((d) => d.open);
        if (!openDrop) return;

        if (e.key === "Escape") {
          e.preventDefault();
          openDrop.open = false;
          const summary = openDrop.querySelector("summary");
          if (summary) summary.focus();
          return;
        }

        if (e.key === "ArrowDown" || e.key === "ArrowUp") {
          const links = Array.from(openDrop.querySelectorAll(".nav-menu-panel a"));
          if (!links.length) return;
          e.preventDefault();
          const cur = links.indexOf(document.activeElement);
          const next = e.key === "ArrowDown"
            ? (cur + 1) % links.length
            : (cur - 1 + links.length) % links.length;
          links[next].focus();
        }
      });
    }

    const menuBtn = document.getElementById("mobile-menu-btn");
    const dialog = document.getElementById("mobile-nav-dialog");
    if (menuBtn && dialog) {
      menuBtn.addEventListener("click", () => {
        if (!dialog.open) {
          dialog.showModal();
          menuBtn.setAttribute("aria-expanded", "true");
        }
      });
      dialog.addEventListener("close", () => {
        menuBtn.setAttribute("aria-expanded", "false");
      });
      dialog.addEventListener("click", (e) => {
        if (e.target === dialog) {
          dialog.close();
        }
      });
      if (window.matchMedia) {
        const mq = window.matchMedia("(min-width: 821px)");
        const onWide = (ev) => {
          if (ev.matches && dialog.open) dialog.close();
        };
        if (typeof mq.addEventListener === "function") {
          mq.addEventListener("change", onWide);
        }
      }
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    syncThemeButton();
    document.querySelectorAll("[role='tablist']").forEach(syncTabIndex);
    initDiagnostic();
    initGlossaryPopover();
    initGlossaryFilter();
    initNavigation();
  });
})();
