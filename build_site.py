#!/usr/bin/env python3
"""
Compilador estatic 0-dependencies per a «Arquitectura de Workspace IA».
Genera:
  - /ca/, /es/, /gl/, /eu/, /en/ (9 pagines HTML + 9 Markdown + demo.html per idioma)
  - index.html arrel (selector i redireccio accessible) i 404.html
  - kit/arquitectura-workspace-ia-kit.zip
  - Validacio d'esquema multilingue, d'enllacos interns, d'ancores #fragment i de privacitat basica
"""

import html
from html.parser import HTMLParser
import importlib
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from demo_data import render_demo_html  # noqa: E402
from shell import RELEASE_DATE, SITE_BASE, VERSION, footer_html, head_common  # noqa: E402
from svgs import (  # noqa: E402
    svg_brand_mark,
    svg_coordinator_pipeline,
    svg_hero_blueprint,
    svg_memory_ceiling,
    svg_sync_321_rgpd,
)

LANGS = ("ca", "es", "gl", "eu", "en")
LANG_ENDONYMS = {"ca": "Català", "es": "Castellano", "gl": "Galego", "eu": "Euskara", "en": "English"}
PAGE_ORDER = ("index", "memoria", "coordinador", "sincronitzacio", "diagnostic", "glossari", "maduresa", "novetats", "credits")
TELEGRAM_GROUPS = ("https://t.me/ChatGPTedu", "https://t.me/vceduca")

FORBIDDEN_GLOSS_TAGS = frozenset({
    "a", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "button",
    "summary", "label", "legend", "figcaption", "svg", "script", "th", "dt",
})
PROSE_GLOSS_TAGS = frozenset({"p", "li", "td"})
VOID_HTML_TAGS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
})


class _GlossaryLinker(HTMLParser):
    """Enllaca de manera determinista la 1a aparicio de cada terme del glossari per pagina."""

    def __init__(self, patterns: List[Tuple[str, re.Pattern[str]]], exact_code: Dict[str, str]) -> None:
        super().__init__(convert_charrefs=False)
        self.patterns = patterns
        self.exact_code = exact_code
        self.seen_ids: Set[str] = set()
        self.out: List[str] = []
        self.stack: List[str] = []
        self._in_code = False
        self._code_start = ""
        self._code_buf: List[str] = []

    def _is_active(self) -> bool:
        return any(t in PROSE_GLOSS_TAGS for t in self.stack) and not any(t in FORBIDDEN_GLOSS_TAGS for t in self.stack)

    def _link_text(self, text: str) -> str:
        if not text.strip():
            return text
        segments: List[Tuple[bool, str]] = [(False, text)]
        for gid, rx in self.patterns:
            if gid in self.seen_ids:
                continue
            new_segments: List[Tuple[bool, str]] = []
            matched = False
            for is_linked, seg in segments:
                if is_linked or matched:
                    new_segments.append((is_linked, seg))
                    continue
                m = rx.search(seg)
                if not m:
                    new_segments.append((False, seg))
                    continue
                matched = True
                self.seen_ids.add(gid)
                if m.start() > 0:
                    new_segments.append((False, seg[:m.start()]))
                hit = m.group(0)
                new_segments.append((
                    True,
                    f'<a class="gloss-term" href="glossari.html#{gid}" data-gloss="{gid}">{hit}</a>',
                ))
                if m.end() < len(seg):
                    new_segments.append((False, seg[m.end():]))
            segments = new_segments
        return "".join(seg for _, seg in segments)

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Any]]) -> None:
        raw = self.get_starttag_text() or f"<{tag}>"
        if tag == "code" and self._is_active() and not self._in_code:
            self._in_code = True
            self._code_start = raw
            self._code_buf = []
            self.stack.append(tag)
            return
        if self._in_code:
            self._code_buf.append(raw)
        else:
            self.out.append(raw)
        if tag not in VOID_HTML_TAGS:
            self.stack.append(tag)

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Any]]) -> None:
        raw = self.get_starttag_text() or f"<{tag} />"
        if self._in_code:
            self._code_buf.append(raw)
        else:
            self.out.append(raw)

    def handle_endtag(self, tag: str) -> None:
        if tag == "code" and self._in_code:
            if self.stack and self.stack[-1] == "code":
                self.stack.pop()
            self._in_code = False
            inner = "".join(self._code_buf)
            key = html.unescape(inner).strip()
            gid = self.exact_code.get(key) or self.exact_code.get(key.lower())
            code_html = f"{self._code_start}{inner}</code>"
            if gid and gid not in self.seen_ids:
                self.seen_ids.add(gid)
                self.out.append(f'<a class="gloss-term" href="glossari.html#{gid}" data-gloss="{gid}">{code_html}</a>')
            else:
                self.out.append(code_html)
            return
        if tag in self.stack:
            while self.stack:
                top = self.stack.pop()
                if top == tag:
                    break
        if self._in_code:
            self._code_buf.append(f"</{tag}>")
        else:
            self.out.append(f"</{tag}>")

    def handle_data(self, data: str) -> None:
        if self._in_code:
            self._code_buf.append(data)
        elif self._is_active():
            self.out.append(self._link_text(data))
        else:
            self.out.append(data)

    def handle_entityref(self, name: str) -> None:
        token = f"&{name};"
        if self._in_code:
            self._code_buf.append(token)
        else:
            self.out.append(token)

    def handle_charref(self, name: str) -> None:
        token = f"&#{name};"
        if self._in_code:
            self._code_buf.append(token)
        else:
            self.out.append(token)

    def handle_comment(self, data: str) -> None:
        token = f"<!--{data}-->"
        if self._in_code:
            self._code_buf.append(token)
        else:
            self.out.append(token)


def inject_glossary_links(main_html: str, page_slug: str, data: Dict[str, Any]) -> str:
    """Enllaca la 1a aparicio de termes del glossari al cos de la pagina i afegeix el popover JSON."""
    if page_slug == "glossari":
        return main_html

    gp = data["pages"]["glossari"]
    alias_pairs: List[Tuple[str, str]] = []
    exact_code: Dict[str, str] = {}
    term_map: Dict[str, Dict[str, str]] = {}

    for t in gp["terms"]:
        gid = t["id"]
        term_map[gid] = {
            "term": t["term"],
            "level": t["level"],
            "levelLabel": gp["levels"][t["level"]],
            "short": t["short"],
        }
        for raw_alias in (a.strip() for a in t["aliases"].split("|") if a.strip()):
            alias_pairs.append((gid, raw_alias))
            exact_code.setdefault(raw_alias, gid)
            exact_code.setdefault(raw_alias.lower(), gid)

    alias_pairs.sort(key=lambda pair: len(pair[1]), reverse=True)
    patterns: List[Tuple[str, re.Pattern[str]]] = []
    for gid, alias in alias_pairs:
        is_acronym = bool(re.fullmatch(r"[A-Z0-9._-]+", alias))
        flags = 0 if is_acronym else re.IGNORECASE
        rx = re.compile(r"(?<![\w./@-])" + re.escape(alias) + r"(?![\w-])", flags)
        patterns.append((gid, rx))

    parser = _GlossaryLinker(patterns, exact_code)
    parser.feed(main_html)
    parser.close()
    linked_html = "".join(parser.out)

    if not parser.seen_ids:
        return linked_html

    payload = {
        "popoverLink": gp["popover_link"],
        "popoverClose": gp["popover_close"],
        "terms": {gid: term_map[gid] for gid in sorted(parser.seen_ids)},
    }
    js_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    popover_html = (
        f'\n<div id="gloss-popover" class="gloss-popover" popover="manual" role="region" '
        f'aria-label="{_e(data["ui"]["nav"]["glossari"])}" hidden></div>'
        f'\n<script type="application/json" id="gloss-page-data">{js_json}</script>\n'
    )
    return linked_html + popover_html


def _e(s: str) -> str:
    return html.escape(s or "")


def _strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "")


def check_key_parity(ref: Any, other: Any, path: str, lang: str) -> List[str]:
    errs: List[str] = []
    if type(ref) is not type(other):
        return [f"[{lang}] Type mismatch at {path}: {type(ref).__name__} vs {type(other).__name__}"]
    if isinstance(ref, dict):
        missing = set(ref.keys()) - set(other.keys())
        extra = set(other.keys()) - set(ref.keys())
        if missing:
            errs.append(f"[{lang}] Missing keys at {path}: {sorted(missing)}")
        if extra:
            errs.append(f"[{lang}] Extra keys at {path}: {sorted(extra)}")
        for k in ref.keys() & other.keys():
            errs.extend(check_key_parity(ref[k], other[k], f"{path}.{k}", lang))
    elif isinstance(ref, list) and len(ref) != len(other):
        errs.append(f"[{lang}] List length mismatch at {path}: {len(ref)} vs {len(other)}")
    return errs


def render_prompt_box(pid: str, title: str, body: str, ui: Dict[str, Any]) -> str:
    return f"""<div class="prompt-box">
  <div class="prompt-head">
    <span class="prompt-title">{_e(title)}</span>
    <button type="button" class="copy-btn" data-copy-target="{_e(pid)}" data-copied="{_e(ui['copied'])}">{_e(ui['copy'])}</button>
  </div>
  <pre class="prompt-body" id="{_e(pid)}" tabindex="0">{_e(body)}</pre>
</div>"""


def render_chapter_pager(page_slug: str, ui: Dict[str, Any]) -> str:
    """Renderitza la navegacio sequencial Anterior / Seguent al peu de lectura."""
    idx = PAGE_ORDER.index(page_slug)
    if idx > 0:
        prev_slug = PAGE_ORDER[idx - 1]
        prev_html = (
            f'<a class="pager-card pager-prev" href="{prev_slug}.html">'
            f'<span class="pager-dir">← {_e(ui["pager_prev"])}</span>'
            f'<strong class="pager-title">{_e(ui["nav"][prev_slug])}</strong>'
            f'</a>'
        )
    else:
        prev_html = '<span class="pager-spacer" aria-hidden="true"></span>'

    if idx < len(PAGE_ORDER) - 1:
        next_slug = PAGE_ORDER[idx + 1]
        next_html = (
            f'<a class="pager-card pager-next" href="{next_slug}.html">'
            f'<span class="pager-dir">{_e(ui["pager_next"])} →</span>'
            f'<strong class="pager-title">{_e(ui["nav"][next_slug])}</strong>'
            f'</a>'
        )
    else:
        next_html = '<span class="pager-spacer" aria-hidden="true"></span>'

    return f'<nav class="chapter-pager" aria-label="{_e(ui["pager_label"])}">{prev_html}{next_html}</nav>'


def render_shell(
    lang: str,
    page_slug: str,
    meta_title: str,
    meta_desc: str,
    main_html: str,
    data: Dict[str, Any],
) -> str:
    ui = data["ui"]
    nd = ui["nav_desc"]

    hreflangs = "\n  ".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE_BASE}/{l}/{page_slug}.html" />'
        for l in LANGS
    )

    lang_options = "".join(
        f'<a class="lang-option" href="../{l}/{page_slug}.html" hreflang="{l}"'
        f'{" aria-current=\"page\"" if l == lang else ""}>'
        f'<span class="lang-code">{l.upper()}</span>'
        f'<span class="lang-name">{_e(LANG_ENDONYMS[l])}</span>'
        f'</a>'
        for l in LANGS
    )

    arch_items = [
        ("01", ui["nav"]["memoria"], nd["memoria"], "memoria.html", page_slug == "memoria"),
        ("02", ui["nav"]["coordinador"], nd["coordinador"], "coordinador.html", page_slug == "coordinador"),
        ("03", ui["nav"]["sincronitzacio"], nd["sincronitzacio"], "sincronitzacio.html", page_slug == "sincronitzacio"),
    ]
    tools_items = [
        ("TEST", ui["nav"]["diagnostic"], nd["diagnostic"], "diagnostic.html", page_slug == "diagnostic"),
        ("DEMO", ui["nav_demo"], nd["demo"], "demo.html", False),
        ("KIT", ui["nav_kit"], nd["kit"], "../kit/arquitectura-workspace-ia-kit.zip", False),
    ]
    proj_items = [
        ("", ui["nav"]["maduresa"], nd["maduresa"], "maduresa.html", page_slug == "maduresa"),
        ("", ui["nav"]["novetats"], nd["novetats"], "novetats.html", page_slug == "novetats"),
        ("", ui["nav"]["credits"], nd["credits"], "credits.html", page_slug == "credits"),
    ]

    def _drop_items(items: List[Tuple[str, str, str, str, bool]]) -> str:
        out: List[str] = []
        for tag, title, desc, href, active in items:
            tag_html = f'<span class="nav-drop-tag">{_e(tag)}</span>' if tag else ""
            out.append(
                f'<a class="nav-drop-item" href="{href}"{" aria-current=\"page\"" if active else ""}>'
                f'<span class="nav-drop-head">{tag_html}<strong>{_e(title)}</strong></span>'
                f'<span class="nav-drop-desc">{_e(desc)}</span>'
                f'</a>'
            )
        return "".join(out)

    arch_active = ' data-active="true"' if page_slug in ("memoria", "coordinador", "sincronitzacio") else ""
    tools_active = ' data-active="true"' if page_slug == "diagnostic" else ""
    proj_active = ' data-active="true"' if page_slug in ("maduresa", "novetats", "credits") else ""

    desktop_nav = f"""
      <a class="nav-top-link" href="index.html"{' aria-current="page"' if page_slug == "index" else ""}>{_e(ui["nav"]["index"])}</a>
      <details class="nav-dropdown" name="top-nav"{arch_active}>
        <summary>{_e(ui["nav_arch"])} <span class="nav-caret" aria-hidden="true">▾</span></summary>
        <div class="nav-menu-panel">{_drop_items(arch_items)}</div>
      </details>
      <details class="nav-dropdown" name="top-nav"{tools_active}>
        <summary>{_e(ui["nav_tools"])} <span class="nav-caret" aria-hidden="true">▾</span></summary>
        <div class="nav-menu-panel">{_drop_items(tools_items)}</div>
      </details>
      <a class="nav-top-link" href="glossari.html"{' aria-current="page"' if page_slug == "glossari" else ""}>{_e(ui["nav"]["glossari"])}</a>
      <details class="nav-dropdown nav-dropdown-end" name="top-nav"{proj_active}>
        <summary>{_e(ui["nav_project"])} <span class="nav-caret" aria-hidden="true">▾</span></summary>
        <div class="nav-menu-panel">{_drop_items(proj_items)}</div>
      </details>"""

    mobile_dialog = f"""
  <dialog id="mobile-nav-dialog" class="mobile-nav-dialog" closedby="any" aria-label="{_e(ui['menu_btn'])}">
    <div class="mobile-nav-head">
      <span class="mobile-nav-brand">{_e(ui['site_title'])}</span>
      <form method="dialog">
        <button type="submit" class="gloss-pop-close" aria-label="{_e(ui['menu_close'])}">×</button>
      </form>
    </div>
    <nav class="mobile-nav-body" aria-label="{_e(ui['menu_btn'])}">
      <div class="mobile-nav-direct">
        <a class="nav-drop-item" href="index.html"{' aria-current="page"' if page_slug == "index" else ""}><strong>{_e(ui["nav"]["index"])}</strong></a>
        <a class="nav-drop-item" href="glossari.html"{' aria-current="page"' if page_slug == "glossari" else ""}><strong>{_e(ui["nav"]["glossari"])}</strong></a>
      </div>
      <div class="mobile-nav-group">
        <span class="mobile-nav-group-title">{_e(ui["nav_arch"])}</span>
        {_drop_items(arch_items)}
      </div>
      <div class="mobile-nav-group">
        <span class="mobile-nav-group-title">{_e(ui["nav_tools"])}</span>
        {_drop_items(tools_items)}
      </div>
      <div class="mobile-nav-group">
        <span class="mobile-nav-group-title">{_e(ui["nav_project"])}</span>
        {_drop_items(proj_items)}
      </div>
    </nav>
  </dialog>"""

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{_e(meta_title)}</title>
  <link rel="canonical" href="{SITE_BASE}/{lang}/{page_slug}.html" />
  {hreflangs}
  {head_common(lang, meta_title, meta_desc, f"{SITE_BASE}/{lang}/{page_slug}.html", ui)}
</head>
<body>
  <a class="skip-link" href="#main-content">{_e(ui['skip_link'])}</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="index.html">
        {svg_brand_mark()}
        <span>{_e(ui['site_title'])}</span>
        <span class="brand-ver">v{VERSION}</span>
      </a>
      <div class="header-tools">
        <details class="nav-dropdown lang-dropdown" name="top-nav">
          <summary class="lang-trigger" aria-label="{_e(ui['lang_label'])}">
            <span class="lang-globe" aria-hidden="true">🌐</span>
            <span>{lang.upper()}</span>
            <span class="nav-caret" aria-hidden="true">▾</span>
          </summary>
          <div class="nav-menu-panel lang-menu-panel" role="group" aria-label="{_e(ui['lang_label'])}">
            {lang_options}
          </div>
        </details>
        <button id="theme-toggle" class="theme-btn" type="button" data-label-dark="{_e(ui['theme_dark'])}" data-label-light="{_e(ui['theme_light'])}">☾</button>
        <button id="mobile-menu-btn" class="mobile-menu-btn" type="button" aria-controls="mobile-nav-dialog" aria-expanded="false">
          <span aria-hidden="true">☰</span>
          <span>{_e(ui['menu_btn'])}</span>
        </button>
      </div>
    </div>
    <nav class="main-nav" aria-label="Primary">
      <div class="main-nav-inner">{desktop_nav}</div>
    </nav>
  </header>
  {mobile_dialog}

  <main id="main-content" class="page-main">
    {main_html}
    {render_chapter_pager(page_slug, ui)}
  </main>

  {footer_html(ui, f"{page_slug}.md")}

  <script src="../assets/app.js"></script>
</body>
</html>
"""


def build_index_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["index"]
    ui = data["ui"]
    metrics_html = "".join(
        f'<div class="metric-card"><div class="metric-val {cls}">{_e(val)}</div><div class="metric-lbl">{_e(lbl)}</div></div>'
        for val, lbl, cls in p["metrics"]
    )
    tabs_btns = "".join(
        f'<button type="button" class="tab-trigger" role="tab" id="btn-{tid}" aria-controls="panel-{tid}" aria-selected="{"true" if i == 0 else "false"}">{_e(tlabel)}</button>'
        for i, (tid, tlabel, _, _) in enumerate(p["tabs"])
    )
    tabs_panels = "".join(
        f'<div class="tab-panel" role="tabpanel" id="panel-{tid}" aria-labelledby="btn-{tid}"{" hidden" if i > 0 else ""}>'
        + render_prompt_box(f"pr-{tid}", ptitle, pbody, ui)
        + "</div>"
        for i, (tid, _, ptitle, pbody) in enumerate(p["tabs"])
    )
    pillars_html = "".join(
        f'<article class="card"><span class="card-tag {cls}">{_e(tag)}</span><h3><a href="{href}">{_e(title)}</a></h3><p>{_e(desc)}</p></article>'
        for tag, title, desc, href, cls in p["pillars"]
    )
    intro_html = "".join(f"<p>{para}</p>" for para in p["intro_ps"])
    gloss_badges_html = "".join(
        f'<span class="status-pill level-{_e(lvl)}">{_e(lbl)}</span>'
        for lvl, lbl in p["glossary_badges"]
    )

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="diagnostic.html">{_e(p['cta_diag'])}</a>
        <a class="btn btn-secondary" href="demo.html">{_e(p['cta_demo'])}</a>
        <a class="btn btn-secondary" href="../kit/arquitectura-workspace-ia-kit.zip">{_e(p['cta_kit'])}</a>
      </div>
      <div class="grid-4 mt-2">{metrics_html}</div>
    </section>

    <figure class="diagram-figure">
      {svg_hero_blueprint(data['svgs'])}
      <figcaption>{_e(p['svg_caption'])}</figcaption>
    </figure>

    <section>
      <h2>{_e(p['intro_h2'])}</h2>
      {intro_html}
      <div class="callout green">
        <strong>{_e(p['beginner_title'])}</strong>
        <p>{p['beginner_body']}</p>
      </div>
    </section>

    <section>
      <h2>{_e(p['quick_h2'])}</h2>
      <p>{_e(p['quick_intro'])}</p>
      <div class="tabs-bar" role="tablist">{tabs_btns}</div>
      {tabs_panels}
    </section>

    <section>
      <h2>{_e(p['pillars_h2'])}</h2>
      <div class="grid-2">{pillars_html}</div>
    </section>

    <section id="glossari">
      <h2>{_e(p['glossary_h2'])}</h2>
      <div class="card gloss-teaser">
        <p>{_e(p['glossary_intro'])}</p>
        <div class="gloss-badge-row">{gloss_badges_html}</div>
        <div class="cta-row">
          <a class="btn btn-primary" href="glossari.html">{_e(p['glossary_cta'])}</a>
        </div>
      </div>
    </section>
    """

    md_lines = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['intro_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["intro_ps"]),
        f"> **{p['beginner_title']}** {_strip_tags(p['beginner_body'])}",
        "",
        f"## {p['quick_h2']}",
        "",
    ]
    for _, tlabel, ptitle, pbody in p["tabs"]:
        md_lines.extend([f"### {tlabel} — {ptitle}", "", "```text", pbody, "```", ""])
    md_lines.append(f"## {p['pillars_h2']}\n")
    for tag, title, desc, href, _ in p["pillars"]:
        md_lines.append(f"- **{tag} · [{title}]({href.replace('.html', '.md')})**: {desc}")
    md_lines.extend([
        "",
        f"## {p['glossary_h2']}",
        "",
        p["glossary_intro"],
        "",
        f"- [{p['glossary_cta']}](glossari.md)",
    ])

    return body, "\n".join(md_lines) + "\n"


def build_memoria_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["memoria"]
    ths = "".join(f"<th>{_e(h)}</th>" for h in p["layers_table_head"])
    trs = "".join(
        "<tr>" + "".join(f"<td>{_e(cell)}</td>" for cell in row) + "</tr>"
        for row in p["layers_rows"]
    )
    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <figure class="diagram-figure">
      {svg_memory_ceiling(data['svgs'])}
      <figcaption>{_e(p['svg_caption'])}</figcaption>
    </figure>

    <section>
      <h2>{_e(p['layers_h2'])}</h2>
      <div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>
    </section>

    <section>
      <h2>{_e(p['shared_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['shared_ps'])}
      <div class="callout terra">
        <strong>{_e(p['case_callout_title'])}</strong>
        <p>{p['case_callout_body']}</p>
      </div>
    </section>

    <section>
      <h2>{_e(p['compare_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['compare_ps'])}
    </section>

    <section>
      <h2>{_e(p['transcript_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['transcript_ps'])}
      {render_prompt_box('mem-transcript-cli', p['transcript_cmd_title'], p['transcript_cmd_body'], data['ui'])}
    </section>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['layers_h2']}",
        "",
        "| " + " | ".join(p["layers_table_head"]) + " |",
        "| " + " | ".join(["---"] * len(p["layers_table_head"])) + " |",
        *("| " + " | ".join(r) + " |" for r in p["layers_rows"]),
        "",
        f"## {p['shared_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["shared_ps"]),
        f"> **{p['case_callout_title']}**: {_strip_tags(p['case_callout_body'])}",
        "",
        f"## {p['compare_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["compare_ps"]),
        f"## {p['transcript_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["transcript_ps"]),
        f"### {p['transcript_cmd_title']}",
        "",
        "```bash",
        p["transcript_cmd_body"],
        "```",
    ]
    return body, "\n".join(md) + "\n"


def build_coordinador_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["coordinador"]
    cards = "".join(
        f'<article class="card"><span class="card-tag {cls}">{_e(code)}</span><h3>{_e(title)}</h3><p>{_e(desc)}</p></article>'
        for code, title, desc, cls in p["features"]
    )
    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
      <div class="callout green">
        <strong>{_e(p['demo_cta_title'])}</strong>
        <p>{_e(p['demo_cta_desc'])}</p>
        <div class="cta-row"><a class="btn btn-primary" href="demo.html">{_e(p['demo_cta_btn'])}</a></div>
      </div>
    </section>

    <figure class="diagram-figure">
      {svg_coordinator_pipeline(data['svgs'])}
      <figcaption>{_e(p['svg_caption'])}</figcaption>
    </figure>

    <section>
      <h2>{_e(p['tax_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['tax_ps'])}
    </section>

    <section>
      <h2>{_e(p['features_h2'])}</h2>
      <div class="grid-2">{cards}</div>
    </section>

    <section>
      <h2>{_e(p['cli_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['cli_ps'])}
    </section>

    <section>
      <h2>{_e(p['vpn_h2'])}</h2>
      {''.join(f'<p>{x}</p>' for x in p['vpn_ps'])}
      {render_prompt_box('coord-vpn-cfg', p['vpn_cmd_title'], p['vpn_cmd_body'], data['ui'])}
    </section>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['tax_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["tax_ps"]),
        f"## {p['features_h2']}",
        "",
        *(f"- **{code} ({title})**: {desc}" for code, title, desc, _ in p["features"]),
        "",
        f"## {p['cli_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["cli_ps"]),
        f"## {p['vpn_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["vpn_ps"]),
        f"### {p['vpn_cmd_title']}",
        "",
        "```yaml",
        p["vpn_cmd_body"],
        "```",
    ]
    return body, "\n".join(md) + "\n"


def build_sincronitzacio_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["sincronitzacio"]
    cards = "".join(
        f'<article class="card"><span class="card-tag {cls}">{_e(tag)}</span><h3>{_e(title)}</h3><p>{_e(desc)}</p></article>'
        for tag, title, desc, cls in p["rule321_cards"]
    )
    ths = "".join(f"<th>{_e(h)}</th>" for h in p["hw_head"])
    trs = "".join(
        "<tr>" + "".join(f"<td>{_e(cell)}</td>" for cell in row) + "</tr>"
        for row in p["hw_rows"]
    )
    pitfalls = "".join(
        f'<details class="accordion"><summary>{_e(t)}</summary><p>{_e(b)}</p></details>'
        for t, b in p["pitfalls"]
    )

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <figure class="diagram-figure">
      {svg_sync_321_rgpd(data['svgs'])}
      <figcaption>{_e(p['svg_caption'])}</figcaption>
    </figure>

    <section>
      <h2>{_e(p['rule321_h2'])}</h2>
      <div class="grid-3">{cards}</div>
    </section>

    <section>
      <h2>{_e(p['hw_h2'])}</h2>
      <p>{p['hw_intro']}</p>
      <div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>
    </section>

    <section>
      <h2>{_e(p['pitfalls_h2'])}</h2>
      {pitfalls}
    </section>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['rule321_h2']}",
        "",
        *(f"- **{tag} · {title}**: {desc}" for tag, title, desc, _ in p["rule321_cards"]),
        "",
        f"## {p['hw_h2']}",
        "",
        _strip_tags(p["hw_intro"]),
        "",
        "| " + " | ".join(p["hw_head"]) + " |",
        "| " + " | ".join(["---"] * len(p["hw_head"])) + " |",
        *("| " + " | ".join(r) + " |" for r in p["hw_rows"]),
        "",
        f"## {p['pitfalls_h2']}",
        "",
        *(f"### {t}\n\n{b}\n" for t, b in p["pitfalls"]),
    ]
    return body, "\n".join(md) + "\n"


def build_diagnostic_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["diagnostic"]
    d = data["diag"]
    ui = data["ui"]

    fieldsets = []
    for q in d["questions"]:
        opts = "".join(
            f'<label class="diag-opt"><input type="radio" name="{_e(q["name"])}" value="{_e(val)}" required /><span>{_e(lbl)}</span></label>'
            for val, lbl in q["options"]
        )
        fieldsets.append(
            f'<fieldset class="diag-fieldset"><legend>{_e(q["legend"])}</legend><div class="diag-options">{opts}</div></fieldset>'
        )

    prompts_html = "".join(
        render_prompt_box(pid, ptitle, pbody, ui) for pid, ptitle, pbody in p["prompts"]
    )
    js_json = json.dumps(d["js_i18n"], ensure_ascii=False).replace("</", "<\\/")

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <section>
      <h2>{_e(d['title'])}</h2>
      <p>{_e(d['intro'])}</p>
      <form id="diag-form">
        {''.join(fieldsets)}
        <div class="cta-row"><button type="submit" class="btn btn-primary">{_e(d['submit'])}</button></div>
      </form>

      <div id="diag-result" class="diag-result" hidden aria-live="polite">
        <span id="diag-level-badge" class="diag-level-badge"></span>
        <h3 id="diag-level-title" style="margin-top:0.25rem;"></h3>
        <p id="diag-level-summary"></p>
        <div class="grid-2 mt-1">
          <div class="card">
            <span class="card-tag green">ADOPT</span>
            <h4>{_e(d['adopt_heading'])}</h4>
            <ul id="diag-adopt-list"></ul>
          </div>
          <div class="card">
            <span class="card-tag terra">SKIP FOR NOW</span>
            <h4>{_e(d['skip_heading'])}</h4>
            <ul id="diag-skip-list"></ul>
          </div>
        </div>
        <div class="prompt-box mt-2">
          <div class="prompt-head">
            <span class="prompt-title">{_e(d['prompt_heading'])}</span>
            <button type="button" class="copy-btn" data-copy-target="diag-custom-prompt" data-copied="{_e(ui['copied'])}">{_e(ui['copy'])}</button>
          </div>
          <pre class="prompt-body" id="diag-custom-prompt" tabindex="0"></pre>
        </div>
      </div>
      <script type="application/json" id="diag-i18n">{js_json}</script>
    </section>

    <section>
      <h2>{_e(p['prompts_h2'])}</h2>
      <p>{p['prompts_intro']}</p>
      {prompts_html}
    </section>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {d['title']}",
        "",
        d["intro"],
        "",
        *(f"- **{q['legend']}**: " + " / ".join(lbl for _, lbl in q["options"]) for q in d["questions"]),
        "",
        f"## {p['prompts_h2']}",
        "",
    ]
    for _, ptitle, pbody in p["prompts"]:
        md.extend([f"### {ptitle}", "", "```text", pbody, "```", ""])
    return body, "\n".join(md) + "\n"


def build_maduresa_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["maduresa"]
    journey_html = "".join(
        f'<article class="card"><span class="card-tag">{_e(t)}</span><p>{_e(b)}</p></article>'
        for t, b in p["journey_steps"]
    )
    ths = "".join(f"<th>{_e(h)}</th>" for h in p["matrix_head"])
    trs = []
    for comp, st_key, evid, notes in p["matrix_rows"]:
        st_lbl = p["status_labels"][st_key]
        trs.append(
            f'<tr><td><strong>{_e(comp)}</strong></td><td><span class="status-pill status-{st_key}">{_e(st_lbl)}</span></td><td>{_e(evid)}</td><td>{_e(notes)}</td></tr>'
        )

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <section>
      <h2>{_e(p['journey_h2'])}</h2>
      <div class="grid-2">{journey_html}</div>
    </section>

    <section>
      <h2>{_e(p['matrix_h2'])}</h2>
      <div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table></div>
    </section>

    <div class="callout">
      <p>{p['transparency_note']}</p>
    </div>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['journey_h2']}",
        "",
        *(f"- **{t}**: {b}" for t, b in p["journey_steps"]),
        "",
        f"## {p['matrix_h2']}",
        "",
        "| " + " | ".join(p["matrix_head"]) + " |",
        "| " + " | ".join(["---"] * len(p["matrix_head"])) + " |",
        *("| " + " | ".join([c, p["status_labels"][s], e, n]) + " |" for c, s, e, n in p["matrix_rows"]),
        "",
        _strip_tags(p["transparency_note"]) + " (credits.md)",
    ]
    return body, "\n".join(md) + "\n"


def build_credits_page(data: Dict[str, Any]) -> tuple[str, str]:
    """Pagina de credits, declaracio MIAE per components, comunitats, citacio, llicencies i privacitat."""
    p = data["pages"]["credits"]
    miae_url = data["miae_url"]
    paras = lambda key: "".join(f"<p>{x}</p>" for x in p[key])
    miae_trs = "".join(
        f'<tr><td><span class="status-pill miae-{_e(num)}">{_e(lvl)}</span></td>'
        f"<td><strong>{_e(comp)}</strong></td><td>{_e(desc)}</td></tr>"
        for num, lvl, comp, desc in p["miae_rows"]
    )
    ths = "".join(f"<th>{_e(h)}</th>" for h in p["miae_head"])
    community_html = "".join(
        f'<article class="card"><span class="card-tag green">Telegram</span>'
        f'<h3><a href="{_e(url)}" target="_blank" rel="noopener noreferrer">{_e(name)}</a></h3>'
        f"<p>{_e(desc)}</p></article>"
        for name, url, desc in p["community"]
    )
    refs_html = "".join(
        f'<li>{_e(text)} <a href="{_e(url)}" target="_blank" rel="noopener noreferrer">{_e(url)}</a></li>'
        for text, url in p["refs"]
    )
    cite = p["cite_body"].replace("{VERSION}", VERSION)

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <section id="autoria">
      <h2>{_e(p['author_h2'])}</h2>
      {paras('author_ps')}
    </section>

    <section id="ia">
      <h2>{_e(p['miae_h2'])}</h2>
      <p>{p['miae_intro']}</p>
      <div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{miae_trs}</tbody></table></div>
      <p>{p['miae_tools']}</p>
      <div class="callout amber"><p>{p['miae_translation_note']}</p></div>
      <div class="cta-row">
        <a class="btn btn-secondary" href="{miae_url}" target="_blank" rel="noopener noreferrer">{_e(p['miae_link_label'])}</a>
      </div>
    </section>

    <section id="comunitat">
      <h2>{_e(p['community_h2'])}</h2>
      <p>{p['community_intro']}</p>
      <div class="grid-2">{community_html}</div>
    </section>

    <section id="referencies">
      <h2>{_e(p['refs_h2'])}</h2>
      <ul>{refs_html}</ul>
    </section>

    <section id="citar">
      <h2>{_e(p['cite_h2'])}</h2>
      {render_prompt_box("pr-cite", p["cite_h2"], cite, data["ui"])}
    </section>

    <section id="llicencies">
      <h2>{_e(p['license_h2'])}</h2>
      {paras('license_ps')}
    </section>

    <section id="privacitat">
      <h2>{_e(p['privacy_h2'])}</h2>
      {paras('privacy_ps')}
    </section>
    """

    md = [
        f"# {p['h1']}", "", f"> {p['lead']}", "",
        f"## {p['author_h2']}", "", *(_strip_tags(x) + "\n" for x in p["author_ps"]),
        f"## {p['miae_h2']}", "", _strip_tags(p["miae_intro"]), "",
        "| " + " | ".join(p["miae_head"]) + " |",
        "| " + " | ".join(["---"] * len(p["miae_head"])) + " |",
        *(f"| {l} | {c} | {d} |" for _, l, c, d in p["miae_rows"]),
        "", _strip_tags(p["miae_tools"]), "", _strip_tags(p["miae_translation_note"]), "",
        f"MIAE 2.1: {miae_url}", "",
        f"## {p['community_h2']}", "", _strip_tags(p["community_intro"]), "",
        *(f"- **[{n}]({u})**: {d}" for n, u, d in p["community"]),
        "", f"## {p['refs_h2']}", "", *(f"- {t} {u}" for t, u in p["refs"]),
        "", f"## {p['cite_h2']}", "", "```text", cite, "```", "",
        f"## {p['license_h2']}", "", *(_strip_tags(x) + "\n" for x in p["license_ps"]),
        f"## {p['privacy_h2']}", "", *(_strip_tags(x) + "\n" for x in p["privacy_ps"]),
    ]
    return body, "\n".join(md) + "\n"


def build_novetats_page(data: Dict[str, Any]) -> tuple[str, str]:
    p = data["pages"]["novetats"]
    ui = data["ui"]
    rel_html = []
    rel_md = []
    for r in p["releases"]:
        items_li = "".join(f"<li>{_e(it)}</li>" for it in r["items"])
        rel_html.append(
            f'<article class="card mt-1"><span class="card-tag">{_e(r["ver"])} · {_e(r["date"])}</span><h3>{_e(r["title"])}</h3><ul>{items_li}</ul></article>'
        )
        rel_md.extend([f"## {r['ver']} ({r['date']}) — {r['title']}", "", *(f"- {it}" for it in r["items"]), ""])

    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <section>
      {render_prompt_box("pr-check-ver", p["check_prompt_title"], p["check_prompt_body"], ui)}
    </section>

    <section>
      {''.join(rel_html)}
    </section>
    """

    md = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"### {p['check_prompt_title']}",
        "",
        "```text",
        p["check_prompt_body"],
        "```",
        "",
        *rel_md,
    ]
    return body, "\n".join(md) + "\n"


def build_glossari_page(data: Dict[str, Any]) -> tuple[str, str]:
    """Pagina dedicada de Glossari multinivell amb cercador i filtres per nivell i categoria."""
    p = data["pages"]["glossari"]
    total = len(p["terms"])

    level_btns = [
        f'<button type="button" class="filter-chip" data-filter-level="all" aria-pressed="true">{_e(p["all_levels"])}</button>'
    ]
    for lvl_key in ("basic", "inter", "adv"):
        level_btns.append(
            f'<button type="button" class="filter-chip" data-filter-level="{lvl_key}" aria-pressed="false">{_e(p["levels"][lvl_key])}</button>'
        )

    cat_btns = [
        f'<button type="button" class="filter-chip" data-filter-cat="all" aria-pressed="true">{_e(p["all_cats"])}</button>'
    ]
    for cat_id, _cat_tag, cat_title in p["categories"]:
        cat_btns.append(
            f'<button type="button" class="filter-chip" data-filter-cat="{_e(cat_id)}" aria-pressed="false">{_e(cat_title)}</button>'
        )

    sections_html: List[str] = []
    md_lines = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
    ]

    for cat_id, cat_tag, cat_title in p["categories"]:
        cat_terms = [t for t in p["terms"] if t["cat"] == cat_id]
        cards_html: List[str] = []
        md_lines.extend([f"## {cat_title}", ""])

        for t in cat_terms:
            lvl_label = p["levels"][t["level"]]
            cards_html.append(
                f'<article class="card gloss-card" id="{_e(t["id"])}" data-level="{_e(t["level"])}" data-cat="{_e(t["cat"])}">'
                f'<div class="gloss-card-head">'
                f'<span class="status-pill level-{_e(t["level"])}">{_e(lvl_label)}</span>'
                f'<a class="gloss-anchor" href="#{_e(t["id"])}" aria-label="{_e(t["term"])}">#</a>'
                f'</div>'
                f'<h3>{_e(t["term"])}</h3>'
                f'<p class="gloss-short"><strong>{_e(p["plain_label"])}:</strong> {_e(t["short"])}</p>'
                f'<p class="gloss-detail"><strong>{_e(p["arch_label"])}:</strong> {_e(t["detail"])}</p>'
                f'<p class="gloss-rel"><span>{_e(p["see_more_label"])}</span> '
                f'<a href="{_e(t["see_href"])}">{_e(t["see_label"])} →</a></p>'
                f'</article>'
            )
            md_lines.extend([
                f"### {t['term']} ({lvl_label})",
                f"- **{p['plain_label']}**: {t['short']}",
                f"- **{p['arch_label']}**: {t['detail']}",
                f"- **{p['see_more_label']}** [{t['see_label']}]({t['see_href'].replace('.html', '.md')})",
                "",
            ])

        sections_html.append(
            f'<section class="gloss-cat-section" data-cat-section="{_e(cat_id)}" id="cat-{_e(cat_id)}">'
            f'<span class="card-tag">{_e(cat_tag)}</span>'
            f'<h2>{_e(cat_title)}</h2>'
            f'<div class="grid-2 gloss-grid">{"".join(cards_html)}</div>'
            f'</section>'
        )

    count_init = p["count_tpl"].replace("{N}", str(total)).replace("{TOTAL}", str(total))
    body = f"""
    <section class="hero">
      <span class="eyebrow">{_e(p['eyebrow'])}</span>
      <h1>{_e(p['h1'])}</h1>
      <p class="lead">{_e(p['lead'])}</p>
    </section>

    <search class="gloss-controls" aria-label="{_e(p['search_label'])}">
      <div class="gloss-search-wrap">
        <label for="gloss-search" class="sr-only">{_e(p['search_label'])}</label>
        <input type="search" id="gloss-search" class="gloss-search-input" placeholder="{_e(p['search_ph'])}" autocomplete="off" />
      </div>
      <div class="filter-group">
        <span class="filter-label">{_e(p['filter_level_label'])}:</span>
        <div class="filter-bar" role="group" aria-label="{_e(p['filter_level_label'])}">{"".join(level_btns)}</div>
      </div>
      <div class="filter-group">
        <span class="filter-label">{_e(p['filter_cat_label'])}:</span>
        <div class="filter-bar" role="group" aria-label="{_e(p['filter_cat_label'])}">{"".join(cat_btns)}</div>
      </div>
      <p id="gloss-count" class="gloss-count" data-tpl="{_e(p['count_tpl'])}" data-total="{total}" aria-live="polite">{_e(count_init)}</p>
    </search>

    <div id="gloss-empty" class="callout amber" hidden>
      <p>{_e(p['empty_msg'])}</p>
    </div>

    {"".join(sections_html)}
    """

    return body, "\n".join(md_lines) + "\n"


BUILDERS = {
    "index": build_index_page,
    "memoria": build_memoria_page,
    "coordinador": build_coordinador_page,
    "sincronitzacio": build_sincronitzacio_page,
    "diagnostic": build_diagnostic_page,
    "glossari": build_glossari_page,
    "maduresa": build_maduresa_page,
    "novetats": build_novetats_page,
    "credits": build_credits_page,
}


def build_root_redirect(all_data: Dict[str, Dict[str, Any]]) -> str:
    cards = "".join(
        f'<a class="card" style="text-decoration:none;" href="{l}/index.html">'
        f'<span class="card-tag">{l.upper()}</span>'
        f'<h3>{_e(all_data[l]["lang_name"])}</h3>'
        f'<p>{_e(all_data[l]["ui"]["site_tagline"])}</p>'
        f"</a>"
        for l in LANGS
    )
    return f"""<!DOCTYPE html>
<html lang="ca">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Arquitectura de Workspace IA (v{VERSION})</title>
  {head_common("ca", "Arquitectura de Workspace IA", all_data["ca"]["pages"]["index"]["meta_desc"], SITE_BASE + "/", all_data["ca"]["ui"], prefix="")}
  <script>
    (function () {{
      if (window.location.search.indexOf("choose=1") !== -1) return;
      var nav = (navigator.language || "ca").toLowerCase().slice(0, 2);
      var supported = ["ca", "es", "gl", "eu", "en"];
      var target = supported.indexOf(nav) !== -1 ? nav : "ca";
      window.location.replace(target + "/index.html");
    }})();
  </script>
</head>
<body>
  <main class="page-main">
    <span class="eyebrow">WORKSPACE ARCHITECTURE · v{VERSION}</span>
    <h1>Arquitectura de Workspace IA</h1>
    <p class="lead">Tria el teu idioma / Elige tu idioma / Escolle o teu idioma / Aukeratu hizkuntza / Choose your language:</p>
    <div class="grid-3">{cards}</div>
  </main>
</body>
</html>
"""


def build_404(all_data: Dict[str, Dict[str, Any]]) -> str:
    """Pagina 404 multilingue. Rutes absolutes perque GitHub Pages la serveix des de qualsevol URL."""
    links = "".join(
        f'<a class="card" style="text-decoration:none;" href="{SITE_BASE}/{l}/index.html">'
        f'<span class="card-tag">{l.upper()}</span><h3>{_e(all_data[l]["lang_name"])}</h3>'
        f'<p>{_e(all_data[l]["ui"]["not_found"])}</p></a>'
        for l in LANGS
    )
    return f"""<!DOCTYPE html>
<html lang="ca">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex" />
  <title>404 · Arquitectura de Workspace IA</title>
  <link rel="icon" type="image/svg+xml" href="{SITE_BASE}/assets/favicon.svg" />
  <link rel="stylesheet" href="{SITE_BASE}/assets/fonts.css" />
  <link rel="stylesheet" href="{SITE_BASE}/assets/style.css" />
</head>
<body>
  <main class="page-main">
    <span class="eyebrow">404</span>
    <h1>Arquitectura de Workspace IA</h1>
    <div class="grid-3">{links}</div>
  </main>
</body>
</html>
"""


def build_kit_zip() -> Path:
    kit_dir = ROOT / "kit"
    zip_path = kit_dir / "arquitectura-workspace-ia-kit.zip"
    files = sorted(
        p for p in kit_dir.iterdir()
        if p.is_file() and p.name != zip_path.name
    )
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, arcname=f"arquitectura-workspace-ia-kit/{f.name}")
    return zip_path


def validate_outputs(all_data: Dict[str, Dict[str, Any]]) -> None:
    """Comprova enllacos interns, ancores #fragment, paritat d'IDs del glossari, absencia de <a> niats i privacitat."""
    broken: List[str] = []
    leaks: List[str] = []
    bad_patterns = [
        re.compile(r"C:\\\\Users\\\\", re.I),
        re.compile(r"C:\\Users\\", re.I),
        re.compile(r"\b192\.168\.\d+\.\d+\b"),
        re.compile(r"\.ts\.net\b", re.I),
    ]

    # Paritat d'IDs canonics del glossari entre els 5 idiomes.
    ref_ids = [t["id"] for t in all_data["ca"]["pages"]["glossari"]["terms"]]
    id_errors: List[str] = []
    for l in LANGS[1:]:
        l_ids = [t["id"] for t in all_data[l]["pages"]["glossari"]["terms"]]
        if l_ids != ref_ids:
            id_errors.append(f"[{l}] Glossary term IDs mismatch vs ca")
    if id_errors:
        raise RuntimeError("Glossary ID parity errors:\n" + "\n".join(id_errors))

    html_files = [ROOT / "index.html"]
    for l in LANGS:
        html_files.extend(sorted((ROOT / l).glob("*.html")))

    # Cache d'IDs presents a cada fitxer HTML per validar ancores #fragment.
    ids_by_file: Dict[Path, Set[str]] = {}
    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        ids_by_file[hf.resolve()] = set(re.findall(r'\bid="([^"]+)"', txt))

    # Coherencia de credits, privacitat i integritat d'enllacos del glossari.
    missing: List[str] = []
    for l in LANGS:
        for hf in sorted((ROOT / l).glob("*.html")):
            txt = hf.read_text(encoding="utf-8")
            if 'href="credits.html' not in txt:
                missing.append(f"{hf.relative_to(ROOT)} sense enllac a credits.html")
            if re.search(r"<a\b[^>]*>(?:(?!</a>).)*<a\b", txt, re.S):
                missing.append(f"{hf.relative_to(ROOT)} conte etiquetes <a> niades")
            for pre_m in re.findall(r"<pre\b[^>]*>.*?</pre>", txt, re.S):
                if "gloss-term" in pre_m:
                    missing.append(f"{hf.relative_to(ROOT)} conte gloss-term dins <pre>")
        credits_txt = (ROOT / l / "credits.html").read_text(encoding="utf-8")
        for url in TELEGRAM_GROUPS:
            if url not in credits_txt:
                missing.append(f"{l}/credits.html sense {url}")
        index_txt = (ROOT / l / "index.html").read_text(encoding="utf-8")
        if not all(url in index_txt for url in TELEGRAM_GROUPS):
            missing.append(f"{l}/index.html sense els grups de Telegram")
    for l in LANGS:
        if not (ROOT / "assets" / "og" / f"og-{l}.png").is_file():
            missing.append(f"Falta imatge Open Graph: assets/og/og-{l}.png")
    for hf in html_files + [ROOT / "404.html"]:
        txt = hf.read_text(encoding="utf-8")
        if "fonts.googleapis" in txt or "fonts.gstatic" in txt or "mirrors.creativecommons.org" in txt:
            missing.append(f"{hf.relative_to(ROOT)} carrega recursos de tercers")
    if missing:
        raise RuntimeError("Credits / privacy / HTML coherence errors:\n" + "\n".join(missing[:30]))

    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        for m in re.findall(r'(?:href|src)="([^"]+)"', txt):
            if m.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if m.startswith("#"):
                frag = m[1:]
                if frag and frag not in ids_by_file.get(hf.resolve(), set()):
                    broken.append(f"{hf.relative_to(ROOT)} -> {m} (anchor not found)")
                continue
            path_part, _, frag = m.partition("#")
            target = (hf.parent / path_part.split("?")[0]).resolve()
            if not target.exists():
                broken.append(f"{hf.relative_to(ROOT)} -> {m}")
            elif frag and target.suffix == ".html":
                if frag not in ids_by_file.get(target, set()):
                    broken.append(f"{hf.relative_to(ROOT)} -> {m} (anchor #{frag} missing in target)")

    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix in {".zip", ".png", ".jpg", ".pyc", ".woff2"} or ".git" in p.parts or "__pycache__" in p.parts or "_privada" in p.parts:
            continue
        if p.name == "build_site.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for rx in bad_patterns:
            if rx.search(txt):
                leaks.append(f"{p.relative_to(ROOT)} matched {rx.pattern}")

    if broken:
        raise RuntimeError("Broken internal links:\n" + "\n".join(broken[:20]))
    if leaks:
        raise RuntimeError("Privacy/path leaks detected:\n" + "\n".join(leaks[:20]))


def main() -> None:
    all_data: Dict[str, Dict[str, Any]] = {}
    for l in LANGS:
        mod = importlib.import_module(f"i18n_{l}")
        all_data[l] = mod.DATA

    ref = all_data["ca"]
    parity_errors: List[str] = []
    for l in LANGS[1:]:
        parity_errors.extend(check_key_parity(ref, all_data[l], "DATA", l))
    if parity_errors:
        raise SystemExit("Schema parity errors:\n" + "\n".join(parity_errors))

    zip_path = build_kit_zip()

    total_html = 0
    total_md = 0
    for l in LANGS:
        out_dir = ROOT / l
        out_dir.mkdir(parents=True, exist_ok=True)
        d = all_data[l]
        for slug in PAGE_ORDER:
            main_html, md_text = BUILDERS[slug](d)
            main_html = inject_glossary_links(main_html, slug, d)
            meta = d["pages"][slug]
            full_html = render_shell(l, slug, meta["meta_title"], meta["meta_desc"], main_html, d)
            (out_dir / f"{slug}.html").write_text(full_html, encoding="utf-8")
            (out_dir / f"{slug}.md").write_text(md_text, encoding="utf-8")
            total_html += 1
            total_md += 1

        demo_html = render_demo_html(l, d["ui"], d["miae_url"])
        (out_dir / "demo.html").write_text(demo_html, encoding="utf-8")
        total_html += 1

    (ROOT / "index.html").write_text(build_root_redirect(all_data), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404(all_data), encoding="utf-8")
    total_html += 2

    validate_outputs(all_data)
    print(f"[OK] Built {total_html} HTML pages, {total_md} Markdown pages, and {zip_path.name}.")


if __name__ == "__main__":
    main()
