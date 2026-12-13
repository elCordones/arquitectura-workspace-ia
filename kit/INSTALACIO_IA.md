# Guia d'Implantació Assistida per a Agents d'Escriptori (v1.4.0)

> Aquest document està pensat per ser llegit directament per qualsevol agent d'IA d'escriptori (**Antigravity / AGY CLI, Claude Code, Codex, Gemini CLI** o similars). Segueix els passos en ordre, **no sobreescriguis fitxers existents de l'usuari sense permís** i pregunta només les dades que no puguis deduir del seu equip.

---

## 0. Auditoria prèvia (obligatòria abans de tocar res)
1. Pregunta o detecta el sistema operatiu, la carpeta principal de projectes i quin agent fa servir l'usuari (`GEMINI.md`, `CLAUDE.md`, `AGENTS.md`).
2. Recompta quants projectes té, si utilitza Git, si treballa en més d'un equip i si tracta dades sensibles o d'alumnat (RGPD: `.xlsx`, `.csv`, `.db`, `.env`).
3. Acorda amb l'usuari quin **Nivell Modular** vol implantar ara (no cal muntar-ho tot el primer dia):
   - **Nivell 1 — Memòria Acotada (3 capes en 4 fitxers):** `AGENTS_TEMPLATE.md` + `PROFILE_TEMPLATE.md` + `NOTES_INDEX_TEMPLATE.md` + `PROJECT_STATUS_TEMPLATE.md`.
   - **Nivell 2 — Governança Multi-Projecte:** Nivell 1 + `scan_projects.py` (Coordinador del Workspace amb auditoria del sostre de 2.000 paraules).
   - **Nivell 3 — Doble Canal Multi-Equip i Blindatge RGPD:** Nivells 1 i 2 + `gitignore_global.txt` + `rclone-filter.txt` + `sync-windows.ps1` (o equivalent macOS/Linux).
   - **Nivell 4 — Ecosistema Complet 3-2-1 amb Node 24/7:** Nivells 1, 2 i 3 + `sync-nas.sh` en un NAS domèstic (Synology, QNAP, TrueNAS), Mini-PC Linux o Raspberry Pi.

---

## 1. Implantació del Nivell 1 (Memòria Acotada en 3 Capes)
1. Crea una carpeta central de configuració dins el workspace (per exemple, `workspace-config/`).
2. Copia `AGENTS_TEMPLATE.md` al fitxer d'instruccions globals del teu agent (`~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md` o `AGENTS.md` a l'arrel).
3. Copia `PROFILE_TEMPLATE.md` com a `workspace-config/PROFILE.md` i omple'l en menys de **200 paraules** amb el perfil tècnic de l'usuari (sense secrets ni dades personals sensibles).
4. Copia `NOTES_INDEX_TEMPLATE.md` com a `workspace-config/notes/INDEX.md` (sostre conjunt `PROFILE.md` + `notes/INDEX.md` **<= 400 paraules**).
5. A cada projecte actiu que no en tingui, crea `PROJECT_STATUS.md` seguint `PROJECT_STATUS_TEMPLATE.md` (sostre estricte **<= 2.000 paraules**; si creix més, mou les actes antigues a `HISTORIC_SESSIONS.md`). En repositoris públics (GitHub Pages), desa'l dins `_privada/PROJECT_STATUS.md`.

## 2. Implantació del Nivell 2 (Coordinador del Workspace)
1. Copia `scan_projects.py` a `workspace-config/scripts/scan_projects.py`.
2. Comprova la versió instal·lada amb `python workspace-config/scripts/scan_projects.py --version` (`1.4.0`). El parser entén etiquetes de `PROJECT_STATUS.md` en els 5 idiomes (`ca`, `es`, `gl`, `eu`, `en`).
3. (Opcional) Adopta prefixos plans de categoria (`EDU - `, `JOC - `, `NAS - `, `PERS - ` o els que prefereixi l'usuari) i crea `workspace-config/config/extra-projects.json` per als projectes que vulguis mantenir només en local fora del workspace principal.
4. Executa `python workspace-config/scripts/scan_projects.py --root "<RUTA_WORKSPACE>" --out-dir "<RUTA_WORKSPACE>"`.
5. Comprova que s'han generat `WORKSPACE_INDEX.json` (inclou `"kit_version"`), `WORKSPACE_DASHBOARD.md` (sempre `< 2.000` paraules) i `WORKSPACE_DASHBOARD.html`.

## 3. Implantació del Nivell 3 (Doble Canal Git + rclone i Blindatge RGPD)
1. **Pas de seguretat obligatori:** Copia `gitignore_global.txt` com a `~/.gitignore_global` (i a `workspace-config/config/.gitignore_global`) i activa'l globalment:
   `git config --global core.excludesfile ~/.gitignore_global`
2. Verifica que `.env`, `*.xlsx`, `*.csv`, `*.db`, `*.sqlite`, `*.pem`, `*.key` i `mcp_config.json` queden ignorats abans de fer cap `git add`. Els scripts `sync-windows.ps1` i `sync-nas.sh` avortaran automàticament si `core.excludesfile` no està actiu.
   - **Fitxers d'exemple no sensibles:** si un projecte necessita incloure un CSV/XLSX de mostra a Git, afegeix `!dades_exemple.csv` al `.gitignore` **local** del projecte (té prioritat sobre la llista global).
3. Per al canal de codi i memòria: crea repositoris **privats** a GitHub (o GitLab/Gitea) i mantén un mapa `workspace-config/config/projects-map.json` (`{"url_repo": "Nom Carpeta"}`) per conservar espais i accents entre sistemes operatius i clonar automàticament projectes nous en un equip net.
4. **Canal privat xifrat (`rclone crypt`, recomanat per a dades RGPD):**
   - Configura primer el remot base al núvol triat (p. ex. `cloud_privat:` amb Google Drive amb **Client ID OAuth propi** a Google Cloud Console, Nextcloud WebDAV, OneDrive o S3).
   - Embolcalla aquest remot amb un remot xifrat client-side **`rclone crypt`** (`rclone config` → tipus `crypt` → nom `cloud_crypt:` → destí `cloud_privat:Workspace_Privat_Sync`). Així tant els continguts com els noms de fitxer arriben xifrats abans de sortir del teu equip. *(Sense `rclone crypt`, la confidencialitat depèn del proveïdor del núvol; en un servidor propi com Nextcloud/WebDAV local és opcional però igualment recomanable.)*
   - Desa `rclone.conf` i la contrasenya + *salt* de `crypt` en un gestor de contrasenyes segur (Bitwarden, KeePassXC, 1Password), mai a Git.
5. **Esborrats definitius (dret de supressió RGPD) i canvis simultanis:**
   - Els scripts usen `rclone copy --update` per defecte per impedir que una carpeta buida esborri el núvol per error. Això comporta dues regles pràctiques:
     1. **Sincronitza abans d'editar el mateix fitxer sensible en un segon equip** (`--update` conserva la versió amb data més recent).
     2. **Per esborrar definitivament un fitxer RGPD sense efecte bumerang**, executa:
        `.\sync-windows.ps1 -Mode purge -PurgeRelativePath "EDU - App/alumnat.csv"`
        (elimina local + remot) i suprimeix-lo també als altres equips abans de fer-hi `push`.
   - **Alternativa avançada (`rclone bisync`):** si necessites propagació automàtica d'esborrats i detecció de conflictes simultanis (`.conflict1`), pots valorar `rclone bisync` (requereix inicialització `--resync` i gestió d'estat).
6. Adapta `sync-windows.ps1` amb el nom del teu `RcloneRemote` (`cloud_crypt:`) i la ruta del workspace.

## 4. Implantació del Nivell 4 (Node 24/7: NAS, Mini-PC o Raspberry Pi)
1. Prepara un servidor de baix consum (Synology/QNAP/TrueNAS amb Docker, Mini-PC Intel N100 amb Linux/Proxmox o Raspberry Pi 4/5 amb SSD).
2. Desplega `sync-nas.sh` en un contenidor Alpine lleuger (`git`, `rclone`, `jq`, `python3`) o una tasca `cron` cada 15 minuts, apuntant `RCLONE_REMOTE` al teu remot `cloud_crypt:`.
3. Activa snapshots del sistema de fitxers (Btrfs o ZFS) per disposar de còpia immutable davant esborrats accidentals o ransomware.
4. (Opcional) Exposa `WORKSPACE_DASHBOARD.html` en mode només lectura (`:ro`) lligat a `127.0.0.1` exclusivament dins d'una xarxa VPN privada (`tailscale serve`, mai `funnel`) per consultar el panell des del mòbil.
