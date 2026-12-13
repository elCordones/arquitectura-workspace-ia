# Credits, AI Usage Transparency & Privacy

> How this guide was created, what role AI played in each component, which teaching communities helped refine it, and why this site sends zero data to third parties.

## Authorship

AI Workspace Architecture was created by David Cordones (2026), drawing on real-world experience operating 50+ educational web apps, classroom games, personal utilities, and home automation projects with desktop AI agents.

All source code for the site generator, templates, and replicable kit is public and auditable at github.com/elCordones/arquitectura-workspace-ia.

## Component-level AI usage disclosure (MIAE 2.1 Framework)

Following Juan José de Haro's Generative AI Integration Framework (MIAE 2.1), we disclose the exact level for each component rather than using a generic label or range:

| MIAE 2.1 Level | Component | Actual human – AI division of work |
| --- | --- | --- |
| Level 4 · Co-creation | Architecture, bounded memory & GDPR security | Design born from the author's real-world experience operating +50 projects, challenged and refined through iterative two-way dialogue with the agent. The author makes all architectural, ceiling, and privacy decisions. |
| Level 4 · Co-creation | Static generator, SVG diagrams, demo & self-assessment quiz | Built in iterative collaboration with content review, structure, accessibility, local font hosting, and privacy auditing directed and validated by the author. |
| Level 5 · Human supervises | Multilingual translations (ES, GL, EU, EN) | AI-generated translations from the Catalan original with automated structural validation and overall supervision by the author, without professional linguistic proofreading. |

Tools and models used: Antigravity (AGY CLI) with models from the Gemini and Claude Opus families, December 2026.

Language note: The Catalan version is the canonical source directly reviewed by the author. The Spanish, Galician, Basque, and English versions are AI-assisted translations (MIAE Level 5) without professional editing; improvements via GitHub are always welcome.

MIAE 2.1: https://jjdeharo.github.io/miae/en/

## Teaching communities & practical feedback

This architecture and its real classroom and privacy requirements were actively shared and refined with fellow educators in two Telegram teaching communities:

- **[ChatGPT-IA-edu](https://t.me/ChatGPTedu)**: Telegram teaching community dedicated to artificial intelligence in education, ethics, privacy, resources, and real classroom practice.
- **[Vibe Coding Educativo](https://t.me/vceduca)**: Telegram teaching community focused on building educational apps, open tools, and workflows with AI agents.

## Inspiration & references

- De Haro, J. J. (2026). Expanded Memory: shared memory for desktop artificial intelligence agents. https://jjdeharo.github.io/memoria-expandida/en/
- De Haro, J. J. (2026). Generative AI Integration Framework for Educational Tasks (MIAE 2.1). https://jjdeharo.github.io/miae/en/
- Agentic AI Foundation. Open AGENTS.md standard for project instructions. https://agents.md/
- Anthropic (2026). Memory and context engineering documentation for agents. https://code.claude.com/docs/en/memory

## How to cite this work

```text
Cordones, D. (2026). AI Workspace Architecture: bounded memory, deterministic coordinator, and GDPR 3-2-1 backup for desktop agents (version 1.4.0). https://elcordones.github.io/arquitectura-workspace-ia/en/
```

## Open licenses & typography

The generator source code and kit scripts are released under the free GNU AGPL v3 license. Texts, templates, and SVG diagrams are published under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).

The Plus Jakarta Sans and JetBrains Mono typefaces are licensed under the SIL Open Font License 1.1 and are self-hosted directly inside this repository.

## Website privacy (Zero tracking)

This is a static website hosted on GitHub Pages with no cookies, no analytics, no trackers, and no requests to third-party servers: both the WOFF2 fonts and the CC BY-SA badge are self-hosted locally to avoid exposing your IP address to Google Fonts or any external CDN.

The only local browser storage used is the light/dark visual theme preference (localStorage: aw_theme). Both the 7-question self-assessment quiz and the interactive Coordinator demo run 100% in your browser and never send any answers off your device.

