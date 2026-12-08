# Arquitectura de Workspace IA

[![Web Multilingüe](https://img.shields.io/badge/GitHub%20Pages-Online-0F5C6E)](https://elcordones.github.io/arquitectura-workspace-ia/)
[![Version](https://img.shields.io/badge/version-1.2.0-1B6B4A)](VERSION.json)
[![Code License: AGPL v3](https://img.shields.io/badge/Code-AGPL%20v3-blue)](LICENSE)
[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content-CC%20BY--SA%204.0-B84A27)](https://creativecommons.org/licenses/by-sa/4.0/)

Guia tècnica didàctica, demo interactiva, test d'autodiagnosi i kit replicable per governar desenes de projectes amb agents d'IA d'escriptori (**AGY CLI, Claude Code, Codex, Gemini CLI**):

- **Memòria acotada en 3 capes + arxiu fred** (`350 / <= 400 / <= 2.000` paraules + rotació lossless a `HISTORIC_SESSIONS.md`).
- **Coordinador del Workspace (`kit/scan_projects.py`)** en Python 3 pur (0 dependències): JSON + Markdown + Dashboard HTML amb semàfor Git, vista global de tasques `[ ]`, activitat 14 dies, auditoria de salut i prompt CLI en 1 clic.
- **Sincronització híbrida 3-2-1 i blindatge RGPD**: doble canal (Git privat + `rclone` protegit per `.gitignore_global`) i node 24/7 adaptable (NAS domèstic Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o operativa sense servidor).
- **Glossari multinivell (33 termes) i definicions in-situ**: subpàgina dedicada (`/{lang}/glossari.html` + `glossari.md`) amb cercador i filtres per nivell (Bàsic / Intermedi / Avançat) i àrea temàtica, connectada amb enllaços puntejats a la 1a aparició per pàgina i popover contextual.
- **5 idiomes** (`ca` canònic; `es`, `gl`, `eu`, `en` traduïts amb IA) amb versió Markdown paral·lela per a agents (`LLMS.md`), fonts WOFF2 allotjades localment (zero rastreig) i targetes Open Graph per a Telegram.

## Enllaços principals
- 🌐 **Web públic:** https://elcordones.github.io/arquitectura-workspace-ia/
- 🤖 **Índex per a agents d'IA:** [LLMS.md](LLMS.md)
- 📦 **Kit replicable (.zip):** [kit/arquitectura-workspace-ia-kit.zip](kit/arquitectura-workspace-ia-kit.zip)
- 🏷️ **Control de versió:** [VERSION.json](VERSION.json)

## Recompilació local (0 dependències)
```bash
python build_site.py
```

## Llicència, Crèdits i MIAE 2.1
- **Autor:** © David Cordones · 2026
- **Codi font i scripts:** GNU AGPL v3 (`LICENSE`)
- **Textos i diagrames:** Creative Commons Reconeixement-CompartirIgual 4.0 Internacional ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/))
- **Transparència d'ús d'IA ([MIAE 2.1](https://jjdeharo.github.io/miae/ca/)):** desglossada per components a `/{lang}/credits.html#ia` — **Nivell 4 (Cocreació)** en arquitectura, codi, diagrames SVG i contingut en català; **Nivell 5 (La persona supervisa)** en les traduccions automàtiques (`es`, `gl`, `eu`, `en`).
- **Inspiració, crèdits i comunitats docents:** Basat en l'experiència real en producció de l'autor, inspirat en *Memòria expandida* i el marc *MIAE* de **Juan José de Haro**, i contrastat amb les comunitats docents de Telegram **[ChatGPT-IA-edu](https://t.me/ChatGPTedu)** i **[Vibe Coding Educativo](https://t.me/vceduca)**.
