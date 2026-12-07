# El Coordinador del Workspace (scan_projects.py)

> Cuando gestionas decenas de carpetas, el problema ya no es programar, sino saber qué hay a medias, qué tiene cambios sin subir a Git y qué proyecto necesita mantenimiento documental.

## Taxonomía plana por prefijos (por qué no subcarpetas profundas)

En lugar de crear árboles anidados (Proyectos/Educacion/CicloSuperior/Mates/...) que alargan las rutas en Windows y dificultan los scripts, todos los proyectos viven en un solo nivel con prefijos visuales estándar: EDU -, JOC -, NAS - y PERS -.

Esto garantiza un orden alfabético natural en el Explorador de archivos, rutas cortas para el terminal CLI y categorización automática instantánea dentro del Coordinador.

## Qué aporta cada salida generada

- **WORKSPACE_INDEX.json (Base de datos estructurada)**: Contiene todos los proyectos, contadores de palabras, estado Git, commits de los últimos 14 días, tareas pendientes y avisos de salud para cualquier automatización o agente.
- **WORKSPACE_DASHBOARD.md (Mapa global de < 2.000 palabras para la IA)**: Permite que el agente responda preguntas transversales («¿qué tarea prioritaria tengo en EDU?») leyendo un único archivo corto en lugar de abrir 50 carpetas.
- **WORKSPACE_DASHBOARD.html (Panel interactivo autocontenido y adaptado a móvil)**: 4 pestañas (Proyectos, Tareas pendientes con detección PRIORITARIO, Actividad 14d y Auditoría), barra de progreso, filtro de cambios Git y diseño responsivo listo para consultar desde el móvil vía VPN.
- **extra-projects.json (Proyectos locales fuera de Git)**: Permite indexar carpetas sensibles o locales (ej. domótica) dentro del mismo panel con la etiqueta LOCAL, sin forzarlas a subir a GitHub ni generar falsos avisos de auditoría.

## Diseñado para flujos CLI (sin depender de ningún IDE)

Cada modal de proyecto incluye tres acciones prácticas para usuarios de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): Copiar comando cd, Copiar ruta y Copiar prompt CLI.

El botón de prompt genera automáticamente un encargo contextual con el nombre del proyecto, el Checkpoint vigente, la primera tarea pendiente, los avisos de auditoría y —si supera las 2.000 palabras— la instrucción exacta para compactar el histórico hacia HISTORIC_SESSIONS.md.

