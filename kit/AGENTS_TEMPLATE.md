# Directrius Globals del Workspace (Plantilla Universal: GEMINI.md / CLAUDE.md / AGENTS.md)

Aquestes regles s'apliquen a tots els projectes i sessions de treball d'aquest workspace.

## 1. Documentació Viva de Projecte (`PROJECT_STATUS.md`)
Cada projecte ha de mantenir un fitxer `PROJECT_STATUS.md` amb:
1. **Especificacions vives**: objectiu, arquitectura, fitxers clau i decisions tècniques.
2. **Estat actual i punt de control (`Checkpoint`)**: resum breu (`- **Estat general**: ...`), feina de la darrera sessió i punt exacte on ens hem quedat (`- **Punt exacte on ens hem quedat**: ...`).
3. **Full de ruta**: llista de tasques pendents `[ ]` i fites completades `[x]`.

## 2. Protocol de Continuïtat i Sostre de Memòria
- **En iniciar sessió en un projecte**: llegeix immediatament el seu `PROJECT_STATUS.md` per recuperar el context sense fer-ho repetir a l'usuari.
- **Al tancament de sessió**: actualitza `PROJECT_STATUS.md` amb el punt exacte on s'ha deixat la feina i les tasques immediates.
- **Sostre de 2.000 paraules per a `PROJECT_STATUS.md`**: mantén sempre `PROJECT_STATUS.md` per sota de les **2.000 paraules**. Quan superi aquest límit, mou sense perdre informació les actes de sessions anteriors i llistes antigues de `[x]` a `HISTORIC_SESSIONS.md` (o `docs/HISTORIC_SESSIONS.md`), que només es consultarà sota demanda.

## 3. Memòria Transversal i Coordinador del Workspace
- **Perfil i Notes Compartides (Sostre <= 400 paraules)**: consulta `workspace-config/PROFILE.md` i `workspace-config/notes/INDEX.md` per conèixer l'entorn operatiu i les decisions transversals. Si un apunt creix, mou-lo a un fitxer propi dins `workspace-config/notes/` i deixa només una línia d'enllaç a `INDEX.md`.
- **Índex Global de Projectes**: per respondre preguntes transversals sobre l'estat del workspace o tasques pendents `[ ]`, consulta primer `WORKSPACE_DASHBOARD.md` o `WORKSPACE_INDEX.json` (generats per `scan_projects.py`) abans d'escanejar totes les carpetes.

## 4. Seguretat i Privacitat
- No pugis mai secrets (`.env`, credencials, claus API, `mcp_config.json`) ni dades personals sensibles o d'alumnat (`.xlsx`, `.csv`, `.db`, `.sqlite`) a repositoris Git.
