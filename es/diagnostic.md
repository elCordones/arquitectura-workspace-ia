# Autodiagnóstico Interactivo y Catálogo de Prompts

> No todo el mundo necesita un NAS ni 50 repositorios. Responde 7 preguntas rápidas para obtener una valoración honesta de qué te encaja —y qué te ahorras—, o utiliza directamente los prompts de auditoría con tu agente.

## Cuestionario de autodiagnóstico (7 preguntas)

Responde según tu organización actual. El cálculo se hace 100% en tu navegador (cero datos enviados) y genera una recomendación modular honesta + un prompt personalizado para tu agente.

- **1. ¿Cuántos proyectos o carpetas activas mantienes habitualmente?**: Entre 1 y 5 proyectos / Entre 6 y 15 proyectos / Más de 15 proyectos (ecosistema grande)
- **2. ¿Desde cuántos equipos trabajas con agentes de IA?**: 1 solo ordenador / 2 equipos (ej. sobremesa + portátil) / Varios equipos y quiero copia automática 24/7
- **3. ¿Qué tipo de datos sensibles hay dentro de tus carpetas?**: Solo código o textos sin datos privados / Claves API, archivos .env o configuraciones MCP / Datos personales o de alumnado (RGPD: .xlsx, .csv, .db)
- **4. ¿Qué herramienta de IA utilizas principalmente?**: Agente de terminal (AGY CLI, Claude Code, Codex, Gemini CLI) / Editor IA (Cursor, Windsurf, VS Code + agente) / Principalmente chat web (pero quiero pasar a agente local)
- **5. ¿Cómo gestionas hoy la memoria entre sesiones?**: Empiezo de cero o vuelvo a explicar el contexto cada vez / Tengo un archivo global de instrucciones, pero sin orden por proyecto / Ya tengo documentos de estado, pero crecen sin límite y se inflan
- **6. ¿Cuál es tu principal cuello de botella ahora mismo?**: Perder el hilo de un proyecto de una semana para otra / No saber de un vistazo qué tengo pendiente o modificado en Git / Miedo a desincronizar equipos o filtrar datos privados en GitHub
- **7. ¿Dispones de algún hardware encendido 24/7 para copias automáticas?**: Ningún servidor extra (solo PC/portátil y nube) / Mini-PC Linux o Raspberry Pi con SSD / NAS doméstico (Synology, QNAP, TrueNAS o similar)

## Catálogo de 4 prompts estándar para tu agente de escritorio

### Prompt 1 · Auditoría diagnóstica de tu equipo (Solo lectura)

```text
Audita mi workspace actual EN MODO SOLO LECTURA (no crees ni modifiques ningún archivo) tomando como referencia https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Analiza y preséntame una tabla breve con:
1. Número de carpetas de proyecto y cuáles tienen documento de estado o README.
2. Recuento de palabras de mis archivos de instrucciones globales y de estado de proyecto (marca los que superen las 2.000 palabras).
3. Riesgos de privacidad: detecta si existen archivos .env, .xlsx, .csv o .db dentro de carpetas con .git y comprueba si tengo core.excludesfile configurado.
4. Recomendación honesta de qué Nivel (1, 2, 3 o 4) de Arquitectura de Workspace IA me aporta más valor ahora mismo.
```

### Prompt 2 · Compactación lossless de un PROJECT_STATUS.md inflado (> 2.000 palabras)

```text
Audita el archivo PROJECT_STATUS.md de este proyecto y cuenta cuántas palabras tiene.
Si supera las 2.000 palabras, aplica una rotación LOSSLESS (cero pérdida de información):
1. Mueve todas las actas de sesiones anteriores (excepto la última) y listas antiguas de tareas completadas [x] a HISTORIC_SESSIONS.md (o docs/HISTORIC_SESSIONS.md).
2. Deja en PROJECT_STATUS.md solo: Especificaciones vigentes, Estado general, Última sesión, Punto exacto donde nos quedamos, enlace a HISTORIC_SESSIONS.md y Tareas pendientes [ ] (eliminando duplicados literales si los hay).
3. Verifica con recuento de palabras que PROJECT_STATUS.md queda por debajo de 2.000 palabras antes de cerrar.
```

### Prompt 3 · Auditoría de blindaje RGPD y secretos antes de sincronizar

```text
Haz una auditoría de seguridad sobre este workspace antes de configurar ninguna sincronización Git:
1. Comprueba si git config --global core.excludesfile apunta a un .gitignore_global válido.
2. Compara sus reglas con https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.
3. Busca en todos los repositorios locales si hay algún archivo .env, .xlsx, .csv, .db, .sqlite o mcp_config.json rastreado por Git (`git ls-files`).
4. Si encuentras riesgos, propón el plan de remediación paso a paso sin subir ni borrar nada automáticamente.
```

### Prompt 4 · Implantar el Coordinador (scan_projects.py) en mi workspace

```text
Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa el código fuente delante de mí para confirmar que no tiene dependencias externas ni rutas extrañas, guárdalo en mi carpeta de scripts del workspace y ejecútalo en local para generar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md y WORKSPACE_DASHBOARD.html.
Al terminar, resúmeme los avisos detectados en la pestaña Auditoría.
```

