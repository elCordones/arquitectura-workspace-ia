# EDU - Arquitectura Workspace IA — Estat i Documentació

## 1. Especificacions del Projecte
- **Objectiu**: Guia pública multilingüe (CA, ES, GL, EU, EN), demo interactiva, qüestionari d'autodiagnosi, glossari docent i kit replicable per difondre l'arquitectura real de memòria acotada (350 / 400 / 2.000 paraules), Coordinador del Workspace (`scan_projects.py`) i backup híbrid 3-2-1 RGPD, sense exposar cap dada sensible ni rastrejar el visitant.
- **Publicació**: Repositori públic `https://github.com/elCordones/arquitectura-workspace-ia` amb GitHub Pages actiu a `https://elcordones.github.io/arquitectura-workspace-ia/`.
- **Arquitectura tècnica**:
  - Generador estàtic en Python 3 pur (`build_site.py`, 0 dependències) a partir de `src/shell.py`, `src/i18n_{ca,es,gl,eu,en}.py`, `src/glossary_{ca,es,gl,eu,en}.py`, `src/svgs.py` i `src/demo_data.py`.
  - Genera 52 pàgines HTML (9 pàgines + `demo.html` per idioma, selector arrel `index.html` i `404.html`), 45 fitxers Markdown per a agents d'IA (`/{lang}/*.md`), `LLMS.md`, `VERSION.json` i `kit/arquitectura-workspace-ia-kit.zip`.
  - Sistema de disseny propi (*Editorial Stone & Deep Petrol Teal + Terracotta Blueprint*), fonts `Plus Jakarta Sans` i `JetBrains Mono` allotjades localment (`assets/fonts/*.woff2`), insígnia CC local (`assets/cc-by-sa.svg`), 5 targetes Open Graph (`assets/og/og-{lang}.png`), arrencada sense parpelleig del mode fosc, pestanyes accessibles per teclat ARIA, llicències AGPL v3 + CC BY-SA 4.0 i pàgina dedicada `credits.html` amb declaració MIAE 2.1 per components (Nivell 4 arquitectura/codi, Nivell 5 traduccions) i enllaços a les comunitats docents de Telegram (`ChatGPT-IA-edu` i `Vibe Coding Educativo`).

---

## 2. Estat Actual i Punt de Control (Darrera sessió: 2026-12-08)
- **Estat general**: 🟢 Versió `v1.2.0` compilada, auditada (52 HTML + 45 MD + `.zip`, 0 enllaços o àncores trencats, 0 filtracions, 0 peticions externes) i publicada a GitHub Pages en els 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
- **Feina realitzada a la darrera sessió (`v1.2.0`)**:
  - [x] Creació dels mòduls multilingües del glossari (`src/glossary_{ca,es,gl,eu,en}.py`) amb 33 termes canònics del corpus explicats en dues capes (definició planera d'1 frase + detall tècnic/aplicació a l'arquitectura) i 3 nivells de lector (Bàsic, Intermedi, Avançat).
  - [x] Nova subpàgina dedicada `/{lang}/glossari.html` + `/{lang}/glossari.md` integrada al menú principal, amb cercador instantani insensible a accents, filtres per nivell i categoria i ressaltat `:target`.
  - [x] Enllaçador determinista (`inject_glossary_links` a `build_site.py`) a la 1a aparició de cada terme per pàgina + popover contextual híbrid (`assets/app.js` i `assets/style.css`) per a escriptori (hover), teclat i tàctil mòbil (1r toc previsualitza, 2n toc o CTA navega a `glossari.html#id`).
  - [x] Substitució de l'acordió de 8 termes de `index.html` per la targeta/crida al nou Glossari complet i ampliació de `validate_outputs()` amb comprovació d'àncores `#fragment`, paritat d'IDs canònics i absència de `<a>` niats o dins `<pre>`.
  - [x] Redisseny del menú superior a 5 ítems agrupats semànticament (`Visió general`, `Arquitectura ▾`, `Eines i Demo ▾`, `Glossari`, `Projecte ▾`) amb desplegables descriptius natius (`<details name="top-nav">`), selector d'idioma compacte (`🌐 CA ▾`), menú mòbil vertical (`<dialog closedby="any">`) i navegació seqüencial `← Anterior / Següent →` al peu de cada capítol.
  - [x] Actualització de `src/shell.py`, `VERSION.json`, `LLMS.md`, `README.md` i `novetats` a `v1.2.0` (`2026-12-08`), compilació final i desplegament a GitHub Pages.
- **Punt exacte on ens hem quedat**:
  - Versió `v1.2.0` en producció a `https://elcordones.github.io/arquitectura-workspace-ia/` amb Glossari multinivell (`/{lang}/glossari.html`), definicions in-situ, menú agrupat, selector d'idioma compacte, menú mòbil `<dialog>` i navegació seqüencial entre capítols.

---

## 3. Full de Ruta (Tasques Pendents)
- [ ] Recollir feedback d'en Juan José de Haro i dels companys de *ChatGPT-IA-edu* i *Vibe Coding Educativo* sobre `v1.2.0`.
- [ ] Afegir a `v1.3.0` el patró de repositoris públics (GitHub Pages) amb `_privada/PROJECT_STATUS.md`: actualitzar `kit/scan_projects.py`, `kit/NOTES_INDEX_TEMPLATE.md`, recompilar el `.zip` del kit i documentar la 5a lliçó en producció als 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
- [ ] Afegir a `v1.3.0` la guia d'exposició mòbil del Coordinador via VPN privada (Tailscale Serve / nginx només-lectura) un cop validada en producció.
- [ ] Incorporar al `kit/` un script opcional de cerca local sobre transcripcions de converses (`transcript.jsonl`) quan entri en producció.
