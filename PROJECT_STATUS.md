# EDU - Arquitectura Workspace IA — Estat i Documentació

## 1. Especificacions del Projecte
- **Objectiu**: Guia pública multilingüe (CA, ES, GL, EU, EN), demo interactiva, qüestionari d'autodiagnosi i kit replicable per difondre l'arquitectura real de memòria acotada (350 / 400 / 2.000 paraules), Coordinador del Workspace (`scan_projects.py`) i backup híbrid 3-2-1 RGPD, sense exposar cap dada sensible.
- **Publicació**: Repositori públic `https://github.com/elCordones/arquitectura-workspace-ia` amb GitHub Pages actiu a `https://elcordones.github.io/arquitectura-workspace-ia/`.
- **Arquitectura tècnica**:
  - Generador estàtic en Python 3 pur (`build_site.py`, 0 dependències) a partir de `src/i18n_{ca,es,gl,eu,en}.py`, `src/svgs.py` i `src/demo_data.py`.
  - Genera 41 pàgines HTML (8 per idioma + selector arrel), 35 fitxers Markdown per a agents d'IA (`/{lang}/*.md`), `LLMS.md`, `VERSION.json` i `kit/arquitectura-workspace-ia-kit.zip`.
  - Sistema de disseny propi (*Editorial Stone & Deep Petrol Teal + Terracotta Blueprint*, mode clar/fosc, 4 diagrames SVG adaptatius, test interactiu de 7 preguntes amb generador de prompt a mida, llicències AGPL v3 + CC BY-SA 4.0 i declaració MIAE 2.1 Nivell 4).

---

## 2. Estat Actual i Punt de Control (Darrera sessió: 2026-12-07)
- **Estat general**: 🟢 Versió `v1.0.0` compilada, auditada en privacitat (0 filtracions) i publicada a GitHub Pages en els 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
- **Feina realitzada a la darrera sessió**:
  - [x] Creació del sistema de disseny propi (`assets/style.css`, `assets/app.js`, `assets/favicon.svg`) i 4 diagrames tècnics SVG vectorials localitzats (`src/svgs.py`).
  - [x] Creació del kit sanititzat (`kit/`) incloent `scan_projects.py`, plantilles de memòria, `.gitignore_global`, `rclone-filter.txt`, `sync-windows.ps1`, `sync-nas.sh` i `arquitectura-workspace-ia-kit.zip`.
  - [x] Redacció completa en 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`), Demo interactiva del Coordinador amb 10 projectes ficticis i Qüestionari d'Autodiagnosi de 7 preguntes.
  - [x] Declaració transparent del marc MIAE 2.1 (Nivell 4 · Cocreació) i sistema de versions (`VERSION.json` + `novetats.html`).
  - [x] Auditoria estricta de privacitat, publicació a GitHub Pages i registre al Coordinador local.
- **Punt exacte on ens hem quedat**:
  - Versió `v1.0.0` en producció a `https://elcordones.github.io/arquitectura-workspace-ia/`. Tots els enllaços interns, l'esquema multilingüe i l'auditoria de privacitat estan verificats.

---

## 3. Full de Ruta (Tasques Pendents)
- [ ] Recollir feedback dels companys dels grups docents (*ChatGPT-IA-edu* / *Vibe Coding Educativo*) per preparar la versió `v1.1.0`.
- [ ] Afegir a `v1.1.0` la guia d'exposició mòbil del Coordinador via VPN privada (Tailscale Serve / nginx només-lectura) un cop validada en producció.
- [ ] Incorporar al `kit/` un script opcional de cerca local sobre transcripcions de converses (`transcript.jsonl`) quan entri en producció.
