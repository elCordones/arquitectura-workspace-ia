# Changelog & Releases

> This guide and its kit use semantic versioning (MAJOR.MINOR.PATCH) published in VERSION.json so your agent can check in a second whether improvements are available.

### Quick prompt to check if you have the latest version

```text
Check https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json and https://elcordones.github.io/arquitectura-workspace-ia/en/novetats.md. Tell me what the latest published version is, what it adds compared to my current setup, and whether it is worth updating my scan_projects.py script or my templates.
```

## v1.4.0 (2026-12-13) — Security hardening (technical audit), multilingual Coordinator, and rclone crypt encryption

- Hardened sync scripts (sync-windows.ps1 and sync-nas.sh): mandatory core.excludesfile verification before any commit, staged-secret blocker, automatic cloning from projects-map.json, and workspace-config push on Windows.
- Hardened private channel: client-side encryption guidance with rclone crypt (cloud_crypt:), -Mode purge for permanent GDPR deletion without boomerang resurrection, copy --update vs bisync trade-offs, and refined symmetric patterns across gitignore_global.txt and rclone-filter.txt.
- Coordinator scan_projects.py v1.4.0 (--version and kit_version in JSON): 5-language parser, noise-free Level 2 audit without projects-map.json, Git error/timeout indicator (⚠️ Git?), post-session commit alert, percent-encoded Markdown links (%20), and guaranteed adaptive < 2,000-word cap for WORKSPACE_DASHBOARD.md.
- Documentation & layout polish: CSS fix for inline .callout > strong line breaks, unified versions across the kit and SVG blueprint, accurate 4-file / 3-layer Level 1 wording, fair nuance on Expanded Memory, and direct Anthropic memory documentation link (incorporating Juan José de Haro's technical review).

## v1.3.0 (2026-12-12) — _privada/PROJECT_STATUS.md pattern, mobile VPN guide, and transcript search script

- Support for public repositories (GitHub Pages) with _privada/PROJECT_STATUS.md: updated kit/scan_projects.py, kit/gitignore_global.txt, kit/rclone-filter.txt, kit/NOTES_INDEX_TEMPLATE.md, and the 5th production lesson across all 5 languages.
- Mobile Coordinator viewer guide over private VPN using a read-only nginx container (:ro) and tailscale serve (zero public exposure).
- New optional kit/search_transcripts.py script (pure Python 3, 0 dependencies) to search past decisions in transcript.jsonl and transcript_full.jsonl without loading full chats into context.

## v1.2.0 (2026-12-08) — Multilevel glossary (33 terms) & in-situ contextual definitions

- New dedicated "Glossary" subpage (glossari.html + glossari.md) in all 5 languages with 33 corpus terms explained in two layers: a 1-sentence plain definition and its technical role in this architecture.
- Accent-insensitive instant search and interactive filters by reader level (Basic, Intermediate, Advanced) and topic area (AI & Context, Memory, Git/GDPR, 24/7 Hardware).
- Hybrid automatic first-occurrence linking per page: subtle dotted underline with an in-situ preview popover (desktop hover, keyboard focus, and mobile touch) plus direct jump and highlight to glossari.html#term.
- Automated internal anchor (#fragment) validation and canonical ID parity checks across all 5 languages in build_site.py.
- Redesigned top menu grouped into 5 semantic items with descriptive dropdowns, compact language selector (🌐), vertical mobile navigation panel (<dialog>), and sequential «← Previous / Next →» chapter pagination.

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

