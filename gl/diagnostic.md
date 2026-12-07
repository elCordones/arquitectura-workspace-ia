# Autodiagnose Interactiva e Catálogo de Prompts

> Non todo o mundo precisa un NAS nin 50 repositorios. Responde 7 preguntas rápidas para obter unha valoración honesta do que che encaixa —e do que aforras—, ou utiliza directamente os prompts de auditoría co teu axente.

## Cuestionario de autodiagnose (7 preguntas)

Responde segundo a túa organización actual. O cálculo faise 100% no teu navegador (cero datos enviados) e xera unha recomendación modular honesta + un prompt personalizado para o teu axente.

- **1. Cantos proxectos ou cartafois activos mantés habitualmente?**: Entre 1 e 5 proxectos / Entre 6 e 15 proxectos / Máis de 15 proxectos (ecosistema grande)
- **2. Desde cantos equipos traballas con axentes de IA?**: 1 só ordenador / 2 equipos (ex. sobremesa + portátil) / Varios equipos e quero copia automática 24/7
- **3. Que tipo de datos sensibles hai dentro dos teus cartafois?**: Só código ou textos sen datos privados / Chaves API, ficheiros .env ou configuracións MCP / Datos persoais ou de alumnado (RGPD: .xlsx, .csv, .db)
- **4. Que ferramenta de IA utilizas principalmente?**: Axente de terminal (AGY CLI, Claude Code, Codex, Gemini CLI) / Editor IA (Cursor, Windsurf, VS Code + axente) / Principalmente chat web (pero quero pasar a axente local)
- **5. Como xestionas hoxe a memoria entre sesións?**: Comezo de cero ou volvo explicar o contexto cada vez / Teño un ficheiro global de instrucións, pero sen orde por proxecto / Xa teño documentos de estado, pero crecen sen límite e ínflanse
- **6. Cal é o teu principal pescozo de botella agora mesmo?**: Perder o fío dun proxecto dunha semana para outra / Non saber dunha ollada que teño pendente ou modificado en Git / Medo a desincronizar equipos ou filtrar datos privados en GitHub
- **7. Dispós dalgún hardware aceso 24/7 para copias automáticas?**: Ningún servidor extra (só PC/portátil e nube) / Mini-PC Linux ou Raspberry Pi con SSD / NAS doméstico (Synology, QNAP, TrueNAS ou similar)

## Catálogo de 4 prompts estándar para o teu axente de escritorio

### Prompt 1 · Auditoría diagnóstica do teu equipo (Só lectura)

```text
Audita o meu workspace actual EN MODO SÓ LECTURA (non crees nin modifiques ningún ficheiro) tomando como referencia https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Analiza e preséntame unha táboa curta con:
1. Número de cartafois de proxecto e cales teñen documento de estado ou README.
2. Reconto de palabras dos meus ficheiros de instrucións globais e de estado de proxecto (marca os que superen 2.000 palabras).
3. Riscos de privacidade: detecta se existen ficheiros .env, .xlsx, .csv ou .db dentro de cartafois con .git e comproba se teño core.excludesfile configurado.
4. Recomendación honesta de que Nivel (1, 2, 3 ou 4) de Arquitectura de Workspace IA me achega máis valor agora mesmo.
```

### Prompt 2 · Compactación lossless dun PROJECT_STATUS.md inflado (> 2.000 palabras)

```text
Audita o ficheiro PROJECT_STATUS.md deste proxecto e conta cantas palabras ten.
Se supera as 2.000 palabras, aplica unha rotación LOSSLESS (cero perda de información):
1. Move todas as actas de sesións anteriores (agás a última) e listas antigas de tarefas completadas [x] a HISTORIC_SESSIONS.md (ou docs/HISTORIC_SESSIONS.md).
2. Deixa en PROJECT_STATUS.md só: Especificacións vixentes, Estado xeral, Última sesión, Punto exacto onde quedamos, ligazón a HISTORIC_SESSIONS.md e Tarefas pendentes [ ] (eliminando duplicados literais se os hai).
3. Verifica con reconto de palabras que PROJECT_STATUS.md queda por debaixo de 2.000 palabras antes de pechar.
```

### Prompt 3 · Auditoría de blindaxe RGPD e segredos antes de sincronizar

```text
Fai unha auditoría de seguridade sobre este workspace antes de configurar ningunha sincronización Git:
1. Comproba se git config --global core.excludesfile apunta a un .gitignore_global válido.
2. Compara as súas regras con https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.
3. Busca en todos os repositorios locais se hai algún ficheiro .env, .xlsx, .csv, .db, .sqlite ou mcp_config.json rastrexado por Git (`git ls-files`).
4. Se atopas riscos, propón o plan de corrección paso a paso sen subir nin borrar nada automaticamente.
```

### Prompt 4 · Implantar o Coordinador (scan_projects.py) no meu workspace

```text
Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa o código fonte diante de min para confirmar que non ten dependencias externas nin rutas estrañas, gárdao no meu cartafol de scripts do workspace e execútao en local para xerar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md e WORKSPACE_DASHBOARD.html.
Ao rematar, resúmeme os avisos detectados na lapela Auditoría.
```

