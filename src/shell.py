"""Peces compartides de la closca HTML (head, peu de pagina) per a totes les pagines i la demo."""

import html
from typing import Any, Dict

SITE_BASE = "https://elcordones.github.io/arquitectura-workspace-ia"
VERSION = "1.2.0"
RELEASE_DATE = "2026-12-08"

# Aplica el tema abans del primer pintat (evita el parpelleig clar -> fosc).
THEME_BOOT = (
    '<script>(function(){try{var t=localStorage.getItem("aw_theme")||'
    '(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");'
    'document.documentElement.setAttribute("data-theme",t);}catch(e){}})();</script>'
)

OG_LOCALES = {"ca": "ca_ES", "es": "es_ES", "gl": "gl_ES", "eu": "eu_ES", "en": "en_GB"}


def _e(s: str) -> str:
    return html.escape(s or "")


def head_common(lang: str, title: str, desc: str, url: str, ui: Dict[str, Any], prefix: str = "../") -> str:
    """Meta comunes: favicon, fonts locals, tema, Open Graph i Twitter Card."""
    og_img = f"{SITE_BASE}/assets/og/og-{lang}.png"
    return f"""<meta name="description" content="{_e(desc)}" />
  <meta name="color-scheme" content="light dark" />
  {THEME_BOOT}
  <link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg" />
  <link rel="stylesheet" href="{prefix}assets/fonts.css" />
  <link rel="stylesheet" href="{prefix}assets/style.css" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{_e(ui['site_title'])}" />
  <meta property="og:title" content="{_e(title)}" />
  <meta property="og:description" content="{_e(desc)}" />
  <meta property="og:url" content="{_e(url)}" />
  <meta property="og:locale" content="{OG_LOCALES.get(lang, 'ca_ES')}" />
  <meta property="og:image" content="{og_img}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{_e(ui['site_title'])} — {_e(ui['site_tagline'])}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{og_img}" />"""


def footer_html(ui: Dict[str, Any], md_href: str = "", prefix: str = "../") -> str:
    """Peu de pagina breu: autoria + llicencies, declaracio IA i enllacos de servei."""
    md_link = f'<a href="{md_href}">{_e(ui["md_link"])}</a>' if md_href else ""
    return f"""<footer class="app-footer">
    <div class="footer-content">
      <div class="footer-row">
        <a class="footer-badge" href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer" title="Creative Commons BY-SA 4.0">
          <img src="{prefix}assets/cc-by-sa.svg" alt="CC BY-SA 4.0" width="88" height="31" />
        </a>
        <p class="footer-line1">© David Cordones · 2026 · <span class="footer-lic">{_e(ui['footer_lic'])}</span></p>
      </div>
      <p class="footer-ai"><a href="credits.html#ia">{_e(ui['footer_miae'])}</a></p>
      <nav class="footer-links" aria-label="{_e(ui['footer_nav_label'])}">
        <a href="credits.html">{_e(ui['footer_credits_link'])}</a>
        <a href="credits.html#privacitat">{_e(ui['footer_privacy_link'])}</a>
        {md_link}
        <a href="{prefix}LLMS.md">{_e(ui['llms_link'])}</a>
        <a href="{prefix}VERSION.json">{_e(ui['ver_link'])} (v{VERSION})</a>
      </nav>
    </div>
  </footer>"""
