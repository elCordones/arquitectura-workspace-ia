# Arquitectura de Workspace IA — Índex per a Agents d'IA (LLMS.md)

> **Versió:** `1.4.0` (2026-12-13) · **Autor:** David Cordones · **Codi:** GNU AGPL v3 · **Contingut:** CC BY-SA 4.0 · **MIAE 2.1:** Nivell 4 (arquitectura i codi) / Nivell 5 (traduccions ES/GL/EU/EN)
> **Web:** https://elcordones.github.io/arquitectura-workspace-ia/
> **Control de versió JSON:** https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json
> **Kit replicable (.zip):** https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip
> **Comunitats docents (Telegram):** [ChatGPT-IA-edu](https://t.me/ChatGPTedu) · [Vibe Coding Educativo](https://t.me/vceduca)

## Resum executiu per a agents (AGY CLI, Claude Code, Codex, Gemini CLI)
Aquesta arquitectura resol la gestió sostenible de desenes de projectes multi-equip amb agents d'IA d'escriptori mitjançant 4 nivells modulars (adopció parcial o total):
1. **Nivell 1 — Memòria Acotada en 3 capes + Arxiu fred**:
   - Capa 1 (`GEMINI.md` / `CLAUDE.md` / `AGENTS.md`, ~350 paraules): regles invariants.
   - Capa 2 (`PROFILE.md` + `notes/INDEX.md`, <= 400 paraules): experiència i decisions compartides entre tots els projectes.
   - Capa 3 (`PROJECT_STATUS.md` o `_privada/PROJECT_STATUS.md` en repositoris públics, <= 2.000 paraules): estat viu i Checkpoint d'un projecte concret.
   - Arxiu fred (`HISTORIC_SESSIONS.md`): actes històriques arxivades sense pèrdua, llegides només sota demanda (0 tokens en arrencar) + cerca local sota demanda amb `kit/search_transcripts.py`.
2. **Nivell 2 — Coordinador del Workspace (`kit/scan_projects.py`)**:
   - Script Python 3 sense dependències externes que escaneja carpetes amb taxonomia plana (`EDU -`, `JOC -`, `NAS -`, `PERS -`) i projectes només-locals (`extra-projects.json`).
   - Genera `WORKSPACE_INDEX.json`, `WORKSPACE_DASHBOARD.md` (< 2.000 paraules, mapa global per a consultes de l'agent) i `WORKSPACE_DASHBOARD.html` (4 pestanyes, semàfor Git, auditoria del sostre de 2.000 paraules i botó de prompt CLI).
3. **Nivell 3 — Sincronització Híbrida i Blindatge RGPD (Doble Canal)**:
   - Canal A (Codi, perfil, notes i skills): Git + GitHub Privat (o GitLab/Gitea) amb `projects-map.json`.
   - Canal B (Secrets `.env`, `mcp_config.json`, `*.pem`/`*.key` i dades sensibles/RGPD `.xlsx`/`.csv`/`.db`): bloquejats a Git amb `.gitignore_global` (verificat obligatòriament pels scripts abans de fer commit) i replicats via `rclone` (`rclone-filter.txt`) cap a un remot xifrat client-side (`rclone crypt`, recomanat) o servidor privat Nextcloud/WebDAV/S3.
4. **Nivell 4 — Ecosistema 3-2-1 amb Node 24/7**:
   - Execució automàtica cada 15 minuts (`kit/sync-nas.sh`) en un NAS domèstic (Synology/QNAP/TrueNAS amb snapshots Btrfs/ZFS), Mini-PC Linux/Proxmox o Raspberry Pi 4/5 amb SSD.

## Mapa de fitxers Markdown per idioma
Cada idioma (`ca`, `es`, `gl`, `eu`, `en`) disposa de:
- `/{lang}/index.md` — Visió general i prompts d'inici ràpid
- `/{lang}/memoria.md` — Memòria acotada en 3 capes i notes compartides
- `/{lang}/coordinador.md` — Coordinador del Workspace (`scan_projects.py`)
- `/{lang}/sincronitzacio.md` — Backup 3-2-1, doble canal RGPD i opcions de maquinari 24/7
- `/{lang}/diagnostic.md` — Qüestionari d'autodiagnosi (7 preguntes) i 4 prompts estàndard
- `/{lang}/glossari.md` — Glossari multinivell de 33 termes del corpus (definició planera + aplicació a l'arquitectura)
- `/{lang}/maduresa.md` — Procés evolutiu i matriu honesta de maduresa per component
- `/{lang}/novetats.md` — Registre de versions (`v1.4.0`) i actualització segura
- `/{lang}/credits.md` — Autoria, declaració MIAE 2.1 per components, comunitats docents, citació, llicències i privacitat zero-rastreig

## Fitxers del Kit (`kit/`)
- `kit/INSTALACIO_IA.md` — Protocol pas a pas perquè un agent auditi i implanti el nivell triat
- `kit/ACTUALITZACIO_IA.md` — Protocol d'actualització segura sense sobreescriure perfil ni projectes
- `kit/AGENTS_TEMPLATE.md`, `kit/PROFILE_TEMPLATE.md`, `kit/NOTES_INDEX_TEMPLATE.md`, `kit/PROJECT_STATUS_TEMPLATE.md`
- `kit/scan_projects.py`, `kit/search_transcripts.py`, `kit/gitignore_global.txt`, `kit/rclone-filter.txt`, `kit/sync-windows.ps1`, `kit/sync-nas.sh`
