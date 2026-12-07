# Autodiagnosi Interactiva i Catàleg de Prompts

> No tothom necessita un NAS ni 50 repositoris. Respon 7 preguntes ràpides per obtenir una valoració honesta de què t'encaixa —i què t'estalvies—, o utilitza directament els prompts d'auditoria amb el teu agent.

## Qüestionari d'autodiagnosi (7 preguntes)

Respon segons la teva organització actual. El càlcul es fa 100% al teu navegador (zero dades enviades) i genera una recomanació modular honesta + un prompt personalitzat per al teu agent.

- **1. Quants projectes o carpetes actives mantens habitualment?**: Entre 1 i 5 projectes / Entre 6 i 15 projectes / Més de 15 projectes (ecosistema gran)
- **2. Des de quants equips treballes amb agents d'IA?**: 1 sol ordinador / 2 equips (ex. sobretaula + portàtil) / Diversos equips i vull còpia automàtica 24/7
- **3. Quin tipus de dades sensibles hi ha dins les teves carpetes?**: Només codi o textos sense dades privades / Claus API, fitxers .env o configuracions MCP / Dades personals o d'alumnat (RGPD: .xlsx, .csv, .db)
- **4. Quina eina d'IA utilitzes principalment?**: Agent de terminal (AGY CLI, Claude Code, Codex, Gemini CLI) / Editor IA (Cursor, Windsurf, VS Code + agent) / Principalment xat web (però vull passar a agent local)
- **5. Com gestiones avui la memòria entre sessions?**: Començo de zero o reexplico el context cada cop / Tinc un fitxer global d'instruccions, però sense ordre per projecte / Ja tinc documents d'estat, però creixen sense límit i s'inflen
- **6. Quin és el teu principal coll d'ampolla ara mateix?**: Perdre el fil d'un projecte d'una setmana a l'altra / No saber d'un cop d'ull què tinc pendent o modificat a Git / Por de desincronitzar equips o filtrar dades privades a GitHub
- **7. Disposes d'algun maquinari encès 24/7 per a còpies automàtiques?**: Cap servidor extra (només PC/portàtil i núvol) / Mini-PC Linux o Raspberry Pi amb SSD / NAS domèstic (Synology, QNAP, TrueNAS o similar)

## Catàleg de 4 prompts estàndard per al teu agent d'escriptori

### Prompt 1 · Auditoria diagnòstica del teu equip (Només lectura)

```text
Audita el meu workspace actual EN MODE NOMÉS LECTURA (no creïs ni modifiquis cap fitxer) prenent com a referència https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Analitza i presenta'm una taula curta amb:
1. Nombre de carpetes de projecte i quines tenen document d'estat o README.
2. Recompte de paraules dels meus fitxers d'instruccions globals i d'estat de projecte (marca els que superin 2.000 paraules).
3. Riscos de privacitat: detecta si existeixen fitxers .env, .xlsx, .csv o .db dins carpetes amb .git i comprova si tinc core.excludesfile configurat.
4. Recomanació honesta de quin Nivell (1, 2, 3 o 4) d'Arquitectura de Workspace IA m'aporta més valor ara mateix.
```

### Prompt 2 · Compactació lossless d'un PROJECT_STATUS.md inflat (> 2.000 paraules)

```text
Audita el fitxer PROJECT_STATUS.md d'aquest projecte i compta quantes paraules té.
Si supera les 2.000 paraules, aplica una rotació LOSSLESS (zero pèrdua d'informació):
1. Mou totes les actes de sessions anteriors (excepte la darrera) i llistes antigues de tasques completades [x] a HISTORIC_SESSIONS.md (o docs/HISTORIC_SESSIONS.md).
2. Deixa a PROJECT_STATUS.md només: Especificacions vigents, Estat general, Darrera sessió, Punt exacte on ens hem quedat, enllaç a HISTORIC_SESSIONS.md i Tasques pendents [ ] (eliminant duplicats literals si n'hi ha).
3. Verifica amb recompte de paraules que PROJECT_STATUS.md queda per sota de 2.000 paraules abans de tancar.
```

### Prompt 3 · Auditoria de blindatge RGPD i secrets abans de sincronitzar

```text
Fes una auditoria de seguretat sobre aquest workspace abans de configurar cap sincronització Git:
1. Comprova si git config --global core.excludesfile apunta a un .gitignore_global vàlid.
2. Compara les seves regles amb https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.
3. Cerca en tots els repositoris locals si hi ha algun fitxer .env, .xlsx, .csv, .db, .sqlite o mcp_config.json rastrejat per Git (`git ls-files`).
4. Si trobes riscos, proposa el pla de remediació pas a pas sense pujar ni esborrar res automàticament.
```

### Prompt 4 · Implantar el Coordinador (scan_projects.py) al meu workspace

```text
Descarrega https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa el codi font davant meu per confirmar que no té dependències externes ni rutes estranyes, desa'l a la meva carpeta de scripts del workspace i executa'l en local per generar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md i WORKSPACE_DASHBOARD.html.
En acabar, resumeix-me els avisos detectats a la pestanya Auditoria.
```

