# EDU - Arquitectura Workspace IA — Estat i Documentació

## 1. Especificacions del Projecte
- **Objectiu**: Guia pública multilingüe (CA, ES, GL, EU, EN), demo interactiva, qüestionari d'autodiagnosi, glossari docent i kit replicable per difondre l'arquitectura real de memòria acotada (350 / 400 / 2.000 paraules), Coordinador del Workspace (`scan_projects.py`) i backup híbrid 3-2-1 RGPD, sense exposar cap dada sensible ni rastrejar el visitant.
- **Publicació**: Repositori públic `https://github.com/elCordones/arquitectura-workspace-ia` amb GitHub Pages actiu a `https://elcordones.github.io/arquitectura-workspace-ia/`.
- **Arquitectura tècnica**:
  - Generador estàtic en Python 3 pur (`build_site.py`, 0 dependències) a partir de `src/shell.py`, `src/i18n_{ca,es,gl,eu,en}.py`, `src/svgs.py` i `src/demo_data.py`.
  - Genera 47 pàgines HTML (8 pàgines + `demo.html` per idioma, selector arrel `index.html` i `404.html`), 40 fitxers Markdown per a agents d'IA (`/{lang}/*.md`), `LLMS.md`, `VERSION.json` i `kit/arquitectura-workspace-ia-kit.zip`.
  - Sistema de disseny propi (*Editorial Stone & Deep Petrol Teal + Terracotta Blueprint*), fonts `Plus Jakarta Sans` i `JetBrains Mono` allotjades localment (`assets/fonts/*.woff2`), insígnia CC local (`assets/cc-by-sa.svg`), 5 targetes Open Graph (`assets/og/og-{lang}.png`), arrencada sense parpelleig del mode fosc, pestanyes accessibles per teclat ARIA, llicències AGPL v3 + CC BY-SA 4.0 i pàgina dedicada `credits.html` amb declaració MIAE 2.1 per components (Nivell 4 arquitectura/codi, Nivell 5 traduccions) i enllaços a les comunitats docents de Telegram (`ChatGPT-IA-edu` i `Vibe Coding Educativo`).

---

## 2. Estat Actual i Punt de Control (Darrera sessió: 2026-12-07)
- **Estat general**: 🟢 Versió `v1.1.0` compilada, auditada en privacitat i coherència (0 filtracions, 0 peticions a tercers) i publicada a GitHub Pages en els 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
- **Feina realitzada a la darrera sessió (`v1.1.0`)**:
  - [x] Creació de la pàgina `credits.html` (`Crèdits i transparència`) amb declaració MIAE 2.1 desglossada per components (N4 arquitectura/codi, N5 traduccions), citació APA, llicències i política de privacitat zero-rastreig; reducció del peu de pàgina a 3 línies netes.
  - [x] Referència i enllaços explícits a les comunitats docents de Telegram **ChatGPT-IA-edu** (`https://t.me/ChatGPTedu`) i **Vibe Coding Educativo** (`https://t.me/vceduca`) a la portada, `maduresa` i `credits`, verificats automàticament per `build_site.py`.
  - [x] Eliminació de recursos externs: fonts WOFF2 i insígnia CC allotjades localment (zero filtració d'IP a Google Fonts), 5 targetes Open Graph `1200×630` per a Telegram, script anti-FOUC del tema fosc, navegació per teclat ARIA a les pestanyes, indicador de scroll mòbil i `404.html`.
  - [x] Itinerari d'entrada per a perfils no tècnics (Nivell 1), glossari desplegable de 8 termes i correcció de coherència de mètriques/terminologia (`350/400/2.000w`, `+50 projectes`, `-89%` acotat al projecte més inflat, eliminació de referències `PWA`).
  - [x] Compilació multilingüe (47 HTML + 40 MD + `.zip`), auditoria de privacitat neta i desplegament a GitHub Pages (`v1.1.0`).
- **Punt exacte on ens hem quedat**:
  - Versió `v1.1.0` en producció a `https://elcordones.github.io/arquitectura-workspace-ia/`. Tots els enllaços interns, l'esquema multilingüe, la coherència de crèdits/Telegram, l'absència de peticions externes i l'auditoria de privacitat estan verificats.

---

## 3. Full de Ruta (Tasques Pendents)
- [ ] Recollir feedback dels companys de *ChatGPT-IA-edu* i *Vibe Coding Educativo* per preparar la versió `v1.2.0`.
- [ ] Afegir a `v1.2.0` la guia d'exposició mòbil del Coordinador via VPN privada (Tailscale Serve / nginx només-lectura) un cop validada en producció.
- [ ] Incorporar al `kit/` un script opcional de cerca local sobre transcripcions de converses (`transcript.jsonl`) quan entri en producció.
