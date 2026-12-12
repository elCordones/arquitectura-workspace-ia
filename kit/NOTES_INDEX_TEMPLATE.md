# Índex de Notes Transversals (Capa 2 — Conjunt amb PROFILE.md <= 400 paraules)

> Apunts i decisions que afecten múltiples projectes. Si una nota supera 10 línies, crea `notes/<tema>.md` i deixa aquí només l'enllaç.

## Referències ràpides
- [PROFILE.md](../PROFILE.md): Entorn operatiu, eines preferides i convencions.
- [WORKSPACE_DASHBOARD.md](../../WORKSPACE_DASHBOARD.md): Tauler resum de tots els projectes i pendents `[ ]`.

## Decisions transversals vigents
- **Sostre de memòria:** `PROFILE.md` + `notes/INDEX.md` <= 400 paraules; cada `PROJECT_STATUS.md` <= 2.000 paraules (rotar històric a `HISTORIC_SESSIONS.md`).
- **Format de documentació:** Utilitzar sempre `- **Estat general**:`, `- **Punt exacte on ens hem quedat**:` i caselles `- [ ]` / `- [x]` compatibles amb `scan_projects.py`.
- **Repositoris públics (GitHub Pages):** Si el repositori és públic i no vols exposar notes internes, desa l'estat a `_privada/PROJECT_STATUS.md` (i `_privada/HISTORIC_SESSIONS.md`). La carpeta `_privada/` està ignorada per Git i sincronitzada per `rclone`.
- **Esborrat de projectes sincronitzats:** Desvincular el repositori de `config/projects-map.json` abans d'eliminar la carpeta local per evitar que torni a clonar-se.
