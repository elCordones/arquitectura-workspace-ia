# Registre de Novetats i Versions

> Aquesta guia i el seu kit utilitzen versionat semàntic (MAJOR.MINOR.PATCH) publicat a VERSION.json perquè el teu agent pugui comprovar en un segon si hi ha millores disponibles.

### Prompt ràpid per comprovar si tens l'última versió

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i https://elcordones.github.io/arquitectura-workspace-ia/ca/novetats.md. Digues-me quina és l'última versió publicada, què aporta respecte a la meva configuració actual i si val la pena actualitzar el meu script scan_projects.py o les meves plantilles.
```

## v1.4.0 (2026-12-13) — Enduriment de seguretat (revisió tècnica), Coordinador multilingüe i xifrat rclone crypt

- Enduriment dels scripts de sincronització (sync-windows.ps1 i sync-nas.sh): comprovació obligatòria de core.excludesfile abans de cap commit, bloqueig de secrets a l'staging, clonació automàtica des de projects-map.json i pujada de workspace-config a Windows.
- Canal privat blindat: recomanació i guia de xifrat client-side amb rclone crypt (cloud_crypt:), mode -Mode purge per a esborrats definitius RGPD sense efecte bumerang, aclariment de copy --update vs bisync i patrons afinats i simètrics entre gitignore_global.txt i rclone-filter.txt.
- Coordinador scan_projects.py v1.4.0 (--version i kit_version al JSON): parser multilingüe per als 5 idiomes, eliminació de falsos avisos al Nivell 2 sense projects-map.json, indicador d'error/timeout de Git (⚠️ Git?), avís de commits posteriors a la darrera sessió documentada, enllaços Markdown codificats (%20) i sostre adaptatiu garantit < 2.000 paraules a WORKSPACE_DASHBOARD.md.
- Coherència documental i maquetació: correcció CSS del salt de línia en .callout > strong, versions unificades al kit i al blueprint SVG, precisió de 4 fitxers en 3 capes al Nivell 1, matís just sobre Memòria expandida i enllaç directe a la documentació de memòria d'Anthropic (a partir de la revisió tècnica de Juan José de Haro).

## v1.3.0 (2026-12-12) — Patró _privada/PROJECT_STATUS.md, guia VPN mòbil i cercador de transcripcions

- Suport a repositoris públics (GitHub Pages) amb _privada/PROJECT_STATUS.md: actualitzats kit/scan_projects.py, kit/gitignore_global.txt, kit/rclone-filter.txt, kit/NOTES_INDEX_TEMPLATE.md i la 5a lliçó en producció als 5 idiomes.
- Guia d'exposició mòbil del Coordinador via VPN privada amb contenidor nginx només-lectura (:ro) i tailscale serve (sense exposició pública).
- Nou script opcional kit/search_transcripts.py (Python 3 pur, 0 dependències) per cercar decisions antigues a transcript.jsonl i transcript_full.jsonl sense carregar converses al context.

## v1.2.0 (2026-12-08) — Glossari multinivell (33 termes) i definicions contextuals in-situ

- Nova subpàgina dedicada «Glossari» (glossari.html + glossari.md) en els 5 idiomes amb 33 termes del corpus explicats en dues capes: definició planera d'1 frase i detall tècnic/aplicació a l'arquitectura.
- Cercador instantani insensible a accents i filtres interactius per nivell de lector (Bàsic, Intermedi, Avançat) i àrea temàtica (IA i Context, Memòria, Git/RGPD, Maquinari 24/7).
- Enllaçat automàtic híbrid a la primera aparició de cada terme per pàgina: subratllat puntejat subtil amb popover de previsualització in-situ (escriptori, teclat i tàctil mòbil) i salt directe amb ressaltat a glossari.html#terme.
- Validació automàtica d'àncores internes (#fragment) i paritat d'IDs canònics entre idiomes a build_site.py.
- Nou menú superior agrupat en 5 ítems amb desplegables descriptius, selector d'idioma compacte (🌐), menú mòbil en panell vertical (<dialog>) i navegació seqüencial «← Anterior / Següent →» al peu de cada capítol.

## v1.1.0 (2026-12-07) — Crèdits i transparència MIAE 2.1, fonts locals RGPD, vista prèvia Telegram i glossari

- Nova pàgina «Crèdits i transparència» (credits.html) amb declaració MIAE 2.1 desglossada per components (Nivell 4 per a arquitectura/codi i Nivell 5 per a traduccions), citació APA, llicències i política de privacitat zero-rastreig, alleugerint el peu de pàgina.
- Referència i enllaços explícits a les comunitats docents de Telegram ChatGPT-IA-edu (t.me/ChatGPTedu) i Vibe Coding Educativo (t.me/vceduca).
- Allotjament local de les tipografies Plus Jakarta Sans i JetBrains Mono (WOFF2) i de la insígnia CC BY-SA: zero peticions a Google Fonts ni a CDNs externs.
- Targetes Open Graph (1200×630 PNG) localitzades en els 5 idiomes per a previsualització neta a Telegram, arrencada sense parpelleig del tema fosc, navegació per teclat ARIA a les pestanyes i pàgina 404 multilingüe.
- Itinerari d'entrada per a perfils no tècnics (Nivell 1), glossari desplegable de 8 termes i correcció de coherència en xifres i terminologia (350/400/2.000w, +50 projectes, precisió de la mètrica -89% i panell responsiu).

## v1.0.0 (2026-12-07) — Publicació inicial multilingüe i Kit Replicable

- Publicació completa en 5 idiomes (Català, Castellà, Gallec, Euskera i Anglès) amb versió Markdown paral·lela per a agents (LLMS.md i .md per pàgina).
- Especificació de la memòria acotada en 3 capes (350 / 400 / 2.000 paraules) + arxiu fred lossless HISTORIC_SESSIONS.md.
- Publicació de scan_projects.py sanititzat (0 dependències) amb semàfor Git, activitat 14 dies, auditoria del límit de 2.000 paraules, extra-projects.json i botó de prompt CLI.
- Demo interactiva en viu del Coordinador amb 10 projectes ficticis i Qüestionari d'Autodiagnosi de 7 preguntes amb generador de prompt a mida.
- Documentació multi-maquinari per al node 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o mode sense servidor) i declaració transparent MIAE 2.1.

