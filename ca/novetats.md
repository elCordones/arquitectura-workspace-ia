# Registre de Novetats i Versions

> Aquesta guia i el seu kit utilitzen versionat semàntic (MAJOR.MINOR.PATCH) publicat a VERSION.json perquè el teu agent pugui comprovar en un segon si hi ha millores disponibles.

### Prompt ràpid per comprovar si tens l'última versió

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i https://elcordones.github.io/arquitectura-workspace-ia/ca/novetats.md. Digues-me quina és l'última versió publicada, què aporta respecte a la meva configuració actual i si val la pena actualitzar el meu script scan_projects.py o les meves plantilles.
```

## v1.0.0 (2026-12-07) — Publicació inicial multilingüe i Kit Replicable

- Publicació completa en 5 idiomes (Català, Castellà, Gallec, Euskera i Anglès) amb versió Markdown paral·lela per a agents (LLMS.md i .md per pàgina).
- Especificació de la memòria acotada en 3 capes (350 / 400 / 2.000 paraules) + arxiu fred lossless HISTORIC_SESSIONS.md.
- Publicació de scan_projects.py sanititzat (0 dependències) amb semàfor Git, activitat 14 dies, auditoria del límit de 2.000 paraules, extra-projects.json i botó de prompt CLI.
- Demo interactiva en viu del Coordinador amb 10 projectes ficticis i Qüestionari d'Autodiagnosi de 7 preguntes amb generador de prompt a mida.
- Documentació multi-maquinari per al node 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o mode sense servidor) i declaració transparent MIAE 2.1 Nivell 4.

