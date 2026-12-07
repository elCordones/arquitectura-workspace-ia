# Registre de Novetats i Versions

> Aquesta guia i el seu kit utilitzen versionat semàntic (MAJOR.MINOR.PATCH) publicat a VERSION.json perquè el teu agent pugui comprovar en un segon si hi ha millores disponibles.

### Prompt ràpid per comprovar si tens l'última versió

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i https://elcordones.github.io/arquitectura-workspace-ia/ca/novetats.md. Digues-me quina és l'última versió publicada, què aporta respecte a la meva configuració actual i si val la pena actualitzar el meu script scan_projects.py o les meves plantilles.
```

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

