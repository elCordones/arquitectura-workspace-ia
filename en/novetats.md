# Changelog & Releases

> This guide and its kit use semantic versioning (MAJOR.MINOR.PATCH) published in VERSION.json so your agent can check in a second whether improvements are available.

### Quick prompt to check if you have the latest version

```text
Check https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json and https://elcordones.github.io/arquitectura-workspace-ia/en/novetats.md. Tell me what the latest published version is, what it adds compared to my current setup, and whether it is worth updating my scan_projects.py script or my templates.
```

## v1.1.0 (2026-12-07) — Credits & MIAE 2.1 transparency, local GDPR fonts, Telegram preview & glossary

- New "Credits & transparency" page (credits.html) with a component-level MIAE 2.1 disclosure (Level 4 for architecture/code and Level 5 for translations), APA citation, licenses, and zero-tracking privacy policy, keeping the footer clean.
- Explicit credit and links to the Telegram teaching communities ChatGPT-IA-edu (t.me/ChatGPTedu) and Vibe Coding Educativo (t.me/vceduca).
- Local self-hosting of Plus Jakarta Sans and JetBrains Mono (WOFF2) fonts and the CC BY-SA badge: zero requests to Google Fonts or external CDNs.
- Localized Open Graph cards (1200×630 PNG) in all 5 languages for clean Telegram link previews, flash-free dark mode startup, ARIA keyboard navigation on tabs, and a multilingual 404 page.
- Non-technical entry path (Level 1), collapsible 8-term glossary, and consistency fixes across figures and terminology (350/400/2,000w, +50 projects, scoped -89% metric, and responsive dashboard).

## v1.0.0 (2026-12-07) — Initial Multilingual Release & Replicable Kit

- Full release in 5 languages (Catalan, Spanish, Galician, Basque, and English) with parallel Markdown versions for agents (LLMS.md and per-page .md).
- Specification of 3-layer bounded memory (350 / 400 / 2,000 words) + lossless cold archive HISTORIC_SESSIONS.md.
- Release of sanitized scan_projects.py (0 dependencies) with Git status indicators, 14-day activity, 2,000-word ceiling audit, extra-projects.json, and 1-click CLI prompt button.
- Live interactive Coordinator Demo with 10 synthetic projects and 7-question Self-Assessment Quiz with tailored prompt generator.
- Multi-hardware documentation for the 24/7 node (Synology/QNAP/TrueNAS NAS, Linux Mini-PC, Raspberry Pi, or serverless mode) and transparent MIAE 2.1 disclosure.

