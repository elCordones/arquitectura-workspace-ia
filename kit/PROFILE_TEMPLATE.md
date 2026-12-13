# Perfil Operatiu (Capa 2 — Mantenir <= 200 paraules)

> No incloure mai contrasenyes, claus API, IPs privades ni dades personals sensibles.

- **Entorn principal:** <Windows / macOS / Linux> amb <AGY CLI / Claude Code / Codex / Gemini CLI>.
- **Idioma de treball:** <Català / Castellà / Gallec / Euskera / Anglès>.
- **Àmbits i taxonomia de carpetes:**
  - `EDU -`: Projectes docents, gestió i avaluació.
  - `JOC -`: Recursos interactius i dinàmiques d'aula.
  - `NAS -`: Servidors domèstics, Docker i automatització.
  - `PERS -`: Projectes personals.
- **Política de sincronització:**
  - Codi i documentació via Git (repos privats per defecte; públics només explícitament).
  - Secrets i dades sensibles (RGPD) exclusivament via canal privat `rclone` (amb remot xifrat client-side `rclone crypt` recomanat sobre núvol comercial, o servidor propi Nextcloud/WebDAV), bloquejats a Git amb `.gitignore_global`.
- **Coordinador:** Estat global indexat amb `workspace-config/scripts/scan_projects.py`.
