#!/usr/bin/env python3
"""
Compilador estatic 0-dependencies per a «Arquitectura de Workspace IA».
Genera:
  - /ca/, /es/, /gl/, /eu/, /en/ (7 pagines HTML + 7 Markdown + demo.html per idioma)
  - index.html arrel (selector i redireccio accessible)
  - kit/arquitectura-workspace-ia-kit.zip
  - Validacio d'esquema multilingue, d'enllacos interns i de privacitat basica
"""

import html
import importlib
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Set

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from demo_data import render_demo_html  # noqa: E402
from svgs import (  # noqa: E402
    svg_brand_mark,
    svg_coordinator_pipeline,
    svg_hero_blueprint,
    svg_memory_ceiling,
    svg_sync_321_rgpd,
)

LANGS = ("ca", "es", "gl", "eu", "en")
PAGE_ORDER = ("index", "memoria", "coordinador", "sincronitzacio", "diagnostic", "maduresa", "novetats")
SITE_BASE = "https://elcordones.github.io/arquitectura-workspace-ia"
VERSION = "1.0.0"
RELEASE_DATE = "2026-12-07"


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


def render_shell(
    lang: str,
    page_slug: str,
    meta_title: str,
    meta_desc: str,
    main_html: str,
    data: Dict[str, Any],
) -> str:
    ui = data["ui"]
    miae_url = data["miae_url"]

    hreflangs = "\n  ".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE_BASE}/{l}/{page_slug}.html" />'
        for l in LANGS
    )

    lang_links = "".join(
        f'<a href="../{l}/{page_slug}.html" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS
    )

    nav_links = "".join(
        f'<a href="{slug}.html"{" aria-current=\"page\"" if slug == page_slug else ""}>{_e(ui["nav"][slug])}</a>'
        for slug in PAGE_ORDER
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{_e(meta_title)}</title>
  <meta name="description" content="{_e(meta_desc)}" />
  <link rel="canonical" href="{SITE_BASE}/{lang}/{page_slug}.html" />
  {hreflangs}
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/style.css" />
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
        <nav class="lang-nav" aria-label="Language">{lang_links}</nav>
        <button id="theme-toggle" class="theme-btn" type="button" data-label-dark="{_e(ui['theme_dark'])}" data-label-light="{_e(ui['theme_light'])}">☾</button>
      </div>
    </div>
    <nav class="main-nav" aria-label="Primary">
      <div class="main-nav-inner">{nav_links}</div>
    </nav>
  </header>

  <main id="main-content" class="page-main">
    {main_html}
  </main>

  <footer class="app-footer">
    <div class="footer-content">
      <div class="footer-badge">
        <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer" title="Creative Commons BY-SA 4.0">
          <img src="https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg" alt="CC BY-SA 4.0" width="88" height="31" />
        </a>
      </div>
      <p class="footer-line1">© David Cordones · 2026</p>
      <p class="footer-line2">
        {_e(ui['footer_lic'])} ·
        <a href="{miae_url}" target="_blank" rel="noopener noreferrer">{_e(ui['footer_miae'])}</a>
      </p>
      <p>{_e(ui['footer_credits'])}</p>
      <div class="footer-links">
        <a href="{page_slug}.md">{_e(ui['md_link'])}</a>
        <a href="../LLMS.md">{_e(ui['llms_link'])}</a>
        <a href="../kit/arquitectura-workspace-ia-kit.zip">{_e(ui['kit_link'])}</a>
        <a href="../VERSION.json">{_e(ui['ver_link'])}</a>
      </div>
    </div>
  </footer>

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
    """

    md_lines = [
        f"# {p['h1']}",
        "",
        f"> {p['lead']}",
        "",
        f"## {p['intro_h2']}",
        "",
        *(_strip_tags(x) + "\n" for x in p["intro_ps"]),
        f"## {p['quick_h2']}",
        "",
    ]
    for _, tlabel, ptitle, pbody in p["tabs"]:
        md_lines.extend([f"### {tlabel} — {ptitle}", "", "```text", pbody, "```", ""])
    md_lines.append(f"## {p['pillars_h2']}\n")
    for tag, title, desc, href, _ in p["pillars"]:
        md_lines.append(f"- **{tag} · [{title}]({href.replace('.html', '.md')})**: {desc}")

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
    miae_url = data["miae_url"]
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
    miae_cards = "".join(
        f'<article class="card"><span class="card-tag terra">{_e(t)}</span><p>{_e(b)}</p></article>'
        for t, b in p["miae_rows"]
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

    <section>
      <h2>{_e(p['miae_h2'])}</h2>
      <p>{p['miae_intro']}</p>
      <div class="grid-2">{miae_cards}</div>
      <div class="cta-row mt-1">
        <a class="btn btn-secondary" href="{miae_url}" target="_blank" rel="noopener noreferrer">{_e(p['miae_link_label'])}</a>
      </div>
    </section>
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
        f"## {p['miae_h2']}",
        "",
        _strip_tags(p["miae_intro"]),
        "",
        *(f"- **{t}**: {b}" for t, b in p["miae_rows"]),
        "",
        f"MIAE 2.1: {miae_url}",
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


BUILDERS = {
    "index": build_index_page,
    "memoria": build_memoria_page,
    "coordinador": build_coordinador_page,
    "sincronitzacio": build_sincronitzacio_page,
    "diagnostic": build_diagnostic_page,
    "maduresa": build_maduresa_page,
    "novetats": build_novetats_page,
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
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />
  <link rel="stylesheet" href="assets/style.css" />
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


def validate_outputs() -> None:
    """Comprova que tots els enllacos interns existeixen i que no hi ha patrons tecnics prohibits."""
    broken: List[str] = []
    leaks: List[str] = []
    bad_patterns = [
        re.compile(r"C:\\\\Users\\\\", re.I),
        re.compile(r"C:\\Users\\", re.I),
        re.compile(r"\b192\.168\.\d+\.\d+\b"),
        re.compile(r"\.ts\.net\b", re.I),
    ]

    html_files = [ROOT / "index.html"]
    for l in LANGS:
        html_files.extend(sorted((ROOT / l).glob("*.html")))

    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        for m in re.findall(r'(?:href|src)="([^"]+)"', txt):
            if m.startswith(("http://", "https://", "#", "mailto:", "data:")):
                continue
            target = (hf.parent / m.split("#")[0].split("?")[0]).resolve()
            if not target.exists():
                broken.append(f"{hf.relative_to(ROOT)} -> {m}")

    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix in {".zip", ".png", ".jpg", ".pyc"} or ".git" in p.parts or "__pycache__" in p.parts:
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
    total_html += 1

    validate_outputs()
    print(f"[OK] Built {total_html} HTML pages, {total_md} Markdown pages, and {zip_path.name}.")


if __name__ == "__main__":
    main()
