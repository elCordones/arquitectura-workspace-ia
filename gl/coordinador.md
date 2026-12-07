# O Coordinador do Workspace (scan_projects.py)

> Cando xestionas decenas de cartafois, o problema xa non é programar, senón saber que hai a medias, que ten cambios sen subir a Git e que proxecto precisa mantemento documental.

## Taxonomía plana por prefixos (por que non subcartafois profundos)

En lugar de crear árbores aniñadas (Proxectos/Educacion/CicloSuperior/Mates/...) que alongan as rutas en Windows e dificultan os scripts, todos os proxectos viven nun só nivel con prefixos visuais estándar: EDU -, JOC -, NAS - e PERS -.

Isto garante unha orde alfabética natural no Explorador de ficheiros, rutas curtas para o terminal CLI e categorización automática instantánea dentro do Coordinador.

## Que achega cada saída xerada

- **WORKSPACE_INDEX.json (Base de datos estruturada)**: Contén todos os proxectos, contadores de palabras, estado Git, commits dos últimos 14 días, tarefas pendentes e avisos de saúde para calquera automatización ou axente.
- **WORKSPACE_DASHBOARD.md (Mapa global de < 2.000 palabras para a IA)**: Permite que o axente responda preguntas transversais («que tarefa prioritaria teño en EDU?») lendo un único ficheiro curto en lugar de abrir 50 cartafois.
- **WORKSPACE_DASHBOARD.html (Panel interactivo autocontido e adaptado a móbil)**: 4 lapelas (Proxectos, Tarefas pendentes con detección PRIORITARIO, Actividade 14d e Auditoría), barra de progreso, filtro de cambios Git e deseño responsivo listo para consultar desde o móbil vía VPN.
- **extra-projects.json (Proxectos locais fóra de Git)**: Permite indexar cartafois sensibles ou locais (ex. domótica) dentro do mesmo panel coa etiqueta LOCAL, sen forzalos a subir a GitHub nin xerar falsos avisos de auditoría.

## Deseñado para fluxos CLI (sen depender de ningún IDE)

Cada modal de proxecto inclúe tres accións prácticas para persoas usuarias de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): Copiar comando cd, Copiar ruta e Copiar prompt CLI.

O botón de prompt xera automaticamente un encargo contextual co nome do proxecto, o Checkpoint vixente, a primeira tarefa pendente, os avisos de auditoría e —se supera as 2.000 palabras— a instrución exacta para compactar o histórico cara a HISTORIC_SESSIONS.md.

