# Guia d'Actualització Segura per a Agents d'IA (v1.4.0)

> Segueix aquest protocol quan l'usuari ja té una versió anterior d'**Arquitectura de Workspace IA** instal·lada i vol actualitzar scripts o regles sense perdre el seu perfil, notes, projectes ni configuracions locals.

## Regles d'Or d'Actualització
1. **NO sobreescriguis mai:** `PROFILE.md`, `notes/*.md`, `config/projects-map.json`, `config/extra-projects.json` ni cap `PROJECT_STATUS.md` dels projectes de l'usuari.
2. **Compara abans de substituir:**
   - Consulta `https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json` per conèixer la versió vigent.
   - Comprova la versió local instal·lada executant `python workspace-config/scripts/scan_projects.py --version` o llegint el camp `"kit_version"` de `WORKSPACE_INDEX.json`.
   - Revisa `{lang}/novetats.md` (p. ex. `ca/novetats.md`, `es/novetats.md`, `en/novetats.md`) per resumir a l'usuari què ha canviat des de la seva versió actual.
3. **Fitxers actualitzables de forma segura (amb còpia de seguretat prèvia `.bak`):**
   - `workspace-config/scripts/scan_projects.py` (substituir pel nou `kit/scan_projects.py`).
   - `workspace-config/scripts/search_transcripts.py` (si l'usuari fa servir el cercador local de transcripcions).
   - Revisar si cal incorporar noves clàusules de `AGENTS_TEMPLATE.md` al fitxer global de l'usuari (`GEMINI.md` / `CLAUDE.md` / `AGENTS.md`) fent fusió manual sense esborrar regles pròpies.
   - Revisar si `gitignore_global.txt`, `rclone-filter.txt`, `sync-windows.ps1` o `sync-nas.sh` afegeixen millores de seguretat (com la verificació obligatòria de `core.excludesfile`, `rclone crypt` o el mode `purge`).
4. **Verificació post-actualització:**
   - Executa `python workspace-config/scripts/scan_projects.py --version` i després `python workspace-config/scripts/scan_projects.py` i verifica exit code `0`.
   - Comprova la pestanya `Auditoria` del dashboard per detectar projectes que superin les 2.000 paraules, errors de Git o commits posteriors a la darrera sessió documentada.
