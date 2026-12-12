# EDU - Arquitectura Workspace IA — Estat i Documentació

## 1. Especificacions del Projecte
- **Objectiu**: Guia pública multilingüe (CA, ES, GL, EU, EN), demo interactiva, qüestionari d'autodiagnosi, glossari docent i kit replicable per difondre l'arquitectura real de memòria acotada (350 / 400 / 2.000 paraules), Coordinador del Workspace (`scan_projects.py`) i backup híbrid 3-2-1 RGPD, sense exposar cap dada sensible ni rastrejar el visitant.
- **Publicació**: Repositori públic `https://github.com/elCordones/arquitectura-workspace-ia` amb GitHub Pages actiu a `https://elcordones.github.io/arquitectura-workspace-ia/`.
- **Arquitectura tècnica**:
  - Generador estàtic en Python 3 pur (`build_site.py`, 0 dependències) a partir de `src/shell.py`, `src/i18n_{ca,es,gl,eu,en}.py`, `src/glossary_{ca,es,gl,eu,en}.py`, `src/svgs.py` i `src/demo_data.py`.
  - Genera 52 pàgines HTML (9 pàgines + `demo.html` per idioma, selector arrel `index.html` i `404.html`), 45 fitxers Markdown per a agents d'IA (`/{lang}/*.md`), `LLMS.md`, `VERSION.json` i `kit/arquitectura-workspace-ia-kit.zip`.
  - Sistema de disseny propi (*Editorial Stone & Deep Petrol Teal + Terracotta Blueprint*), fonts `Plus Jakarta Sans` i `JetBrains Mono` allotjades localment (`assets/fonts/*.woff2`), insígnia CC local (`assets/cc-by-sa.svg`), 5 targetes Open Graph (`assets/og/og-{lang}.png`), arrencada sense parpelleig del mode fosc, pestanyes accessibles per teclat ARIA, llicències AGPL v3 + CC BY-SA 4.0 i pàgina dedicada `credits.html` amb declaració MIAE 2.1 per components (Nivell 4 arquitectura/codi, Nivell 5 traduccions) i enllaços a les comunitats docents de Telegram (`ChatGPT-IA-edu` i `Vibe Coding Educativo`).

---

## 2. Estat Actual i Punt de Control (Darrera sessió: 2026-12-12)
- **Estat general**: 🟢 Versió `v1.3.0` compilada i validada localment (52 HTML + 45 MD + `.zip`, 0 enllaços o àncores trencats, 0 filtracions, 0 peticions externes); pendent de pujar a GitHub (`git push`).
- **Feina realitzada a la darrera sessió (`v1.3.0`)**:
  - [x] Patró de repositoris públics amb `_privada/PROJECT_STATUS.md`: actualitzats `kit/scan_projects.py`, `kit/gitignore_global.txt`, `kit/rclone-filter.txt`, `kit/NOTES_INDEX_TEMPLATE.md` i afegida la 5a lliçó en producció als 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
  - [x] Documentada la guia d'exposició mòbil del Coordinador via VPN privada (`nginx:alpine` només-lectura `:ro` a `127.0.0.1` + `tailscale serve`, sense `funnel`) a `coordinador` i `maduresa` en els 5 idiomes.
  - [x] Creat l'script opcional `kit/search_transcripts.py` (Python 3 pur, 0 dependències) per cercar a `transcript.jsonl` / `transcript_full.jsonl` i documentat a `memoria` i `maduresa` en els 5 idiomes.
  - [x] Actualitzats `build_site.py`, `VERSION.json`, `LLMS.md` i `novetats` a `v1.3.0`, i recompilats tots els HTML/MD i `kit/arquitectura-workspace-ia-kit.zip`.
- **Punt exacte on ens hem quedat**:
  - `v1.3.0` compilada i validada en local; pendent fer commit/push a `origin/main` i abordar els punts de la revisió tècnica del 09-12-2026 (`2026-12-09-revisio-arquitectura-workspace-ia.md`).

---

## 3. Full de Ruta (Tasques Pendents)
- [ ] Revisar els canvis de `v1.3.0` i fer `git commit` + `git push` a GitHub Pages.
- [ ] Abordar els 10 punts + suggeriment de l'auditoria [2026-12-09-revisio-arquitectura-workspace-ia.md](2026-12-09-revisio-arquitectura-workspace-ia.md) (prioritat alta: comprovació `core.excludesfile` a `sync-windows.ps1` i xifrat `rclone crypt` / aclariment; mitjana: patrons `gitignore_global.txt`/`rclone-filter.txt`, `bisync`/esborrats, clonació Windows i suport multilingüe a `scan_projects.py`).
- [ ] Recollir feedback d'en Juan José de Haro i dels companys de *ChatGPT-IA-edu* i *Vibe Coding Educativo*.
