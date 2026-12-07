# Guia d'Implantació Assistida per a Agents d'Escriptori (v1.0.0)

> Aquest document està pensat per ser llegit directament per qualsevol agent d'IA d'escriptori (**Antigravity / AGY CLI, Claude Code, Codex, Gemini CLI** o similars). Segueix els passos en ordre, **no sobreescriguis fitxers existents de l'usuari sense permís** i pregunta només les dades que no puguis deduir del seu equip.

---

## 0. Auditoria prèvia (obligatòria abans de tocar res)
1. Pregunta o detecta el sistema operatiu, la carpeta principal de projectes i quin agent fa servir l'usuari (`GEMINI.md`, `CLAUDE.md`, `AGENTS.md`).
2. Recompta quants projectes té, si utilitza Git, si treballa en més d'un equip i si tracta dades sensibles o d'alumnat (RGPD: `.xlsx`, `.csv`, `.db`, `.env`).
3. Acorda amb l'usuari quin **Nivell Modular** vol implantar ara (no cal muntar-ho tot el primer dia):
   - **Nivell 1 — Memòria Acotada (3 capes):** `AGENTS_TEMPLATE.md` + `PROFILE_TEMPLATE.md` + `NOTES_INDEX_TEMPLATE.md` + `PROJECT_STATUS_TEMPLATE.md`.
   - **Nivell 2 — Governança Multi-Projecte:** Nivell 1 + `scan_projects.py` (Coordinador del Workspace amb auditoria del sostre de 2.000 paraules).
   - **Nivell 3 — Doble Canal Multi-Equip i Blindatge RGPD:** Nivells 1 i 2 + `gitignore_global.txt` + `rclone-filter.txt` + `sync-windows.ps1` (o equivalent macOS/Linux).
   - **Nivell 4 — Ecosistema Complet 3-2-1 amb Node 24/7:** Nivells 1, 2 i 3 + `sync-nas.sh` en un NAS domèstic (Synology, QNAP, TrueNAS), Mini-PC Linux o Raspberry Pi.

---

## 1. Implantació del Nivell 1 (Memòria Acotada en 3 Capes)
1. Crea una carpeta central de configuració dins el workspace (per exemple, `workspace-config/`).
2. Copia `AGENTS_TEMPLATE.md` al fitxer d'instruccions globals del teu agent (`~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md` o `AGENTS.md` a l'arrel).
3. Copia `PROFILE_TEMPLATE.md` com a `workspace-config/PROFILE.md` i omple'l en menys de **200 paraules** amb el perfil tècnic de l'usuari (sense secrets ni dades personals sensibles).
4. Copia `NOTES_INDEX_TEMPLATE.md` com a `workspace-config/notes/INDEX.md` (sostre conjunt `PROFILE.md` + `notes/INDEX.md` **<= 400 paraules**).
5. A cada projecte actiu que no en tingui, crea `PROJECT_STATUS.md` seguint `PROJECT_STATUS_TEMPLATE.md` (sostre estricte **<= 2.000 paraules**; si creix més, mou les actes antigues a `HISTORIC_SESSIONS.md`).

## 2. Implantació del Nivell 2 (Coordinador del Workspace)
1. Copia `scan_projects.py` a `workspace-config/scripts/scan_projects.py`.
2. (Opcional) Adopta prefixos plans de categoria (`EDU - `, `JOC - `, `NAS - `, `PERS - ` o els que prefereixi l'usuari) i crea `workspace-config/config/extra-projects.json` per als projectes que vulguis mantenir només en local fora del workspace principal.
3. Executa `python workspace-config/scripts/scan_projects.py --root "<RUTA_WORKSPACE>" --out-dir "<RUTA_WORKSPACE>"`.
4. Comprova que s'han generat `WORKSPACE_INDEX.json`, `WORKSPACE_DASHBOARD.md` i `WORKSPACE_DASHBOARD.html`.

## 3. Implantació del Nivell 3 (Doble Canal Git + rclone i Blindatge RGPD)
1. **Pas de seguretat obligatori:** Copia `gitignore_global.txt` com a `~/.gitignore_global` i activa'l globalment:
   `git config --global core.excludesfile ~/.gitignore_global`
2. Verifica que `.env`, `*.xlsx`, `*.csv`, `*.db`, `*.sqlite` i `mcp_config.json` queden ignorats abans de fer cap `git add`.
3. Per al canal de codi i memòria: crea repositoris **privats** a GitHub (o GitLab/Gitea) i mantén un mapa `workspace-config/config/projects-map.json` (`{"url_repo": "Nom Carpeta"}`) per conservar espais i accents entre sistemes operatius.
4. Per al canal privat (secrets i dades RGPD): configura `rclone` cap al núvol privat triat (Google Drive amb **Client ID OAuth propi** a Google Cloud Console, Nextcloud WebDAV, OneDrive o S3) utilitzant `rclone-filter.txt`.
5. Adapta `sync-windows.ps1` amb el nom del teu `RcloneRemote` i la ruta del workspace.

## 4. Implantació del Nivell 4 (Node 24/7: NAS, Mini-PC o Raspberry Pi)
1. Prepara un servidor de baix consum (Synology/QNAP/TrueNAS amb Docker, Mini-PC Intel N100 amb Linux/Proxmox o Raspberry Pi 4/5 amb SSD).
2. Desplega `sync-nas.sh` en un contenidor Alpine lleuger (`git`, `rclone`, `jq`, `python3`) o una tasca `cron` cada 15 minuts.
3. Activa snapshots del sistema de fitxers (Btrfs o ZFS) per disposar de còpia immutable davant esborrats accidentals o ransomware.
4. (Opcional) Exposa `WORKSPACE_DASHBOARD.html` en mode només lectura (`:ro`) exclusivament dins d'una xarxa VPN privada (p. ex. Tailscale / WireGuard) per consultar el panell des del mòbil.
