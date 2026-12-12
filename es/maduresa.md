# Proceso Evolutivo y Estado de Madurez Actual

> Una arquitectura solo es útil si explica también qué ha fallado por el camino, qué está consolidado en el día a día y qué sigue en fase de exploración.

## Cómo ha evolucionado el sistema (de 2 capas a la arquitectura actual)

- **Fase 1 · Continuidad básica**: Un archivo PROJECT_STATUS.md por proyecto y reglas globales en GEMINI.md. Resuelve la pérdida de contexto dentro de cada proyecto, pero sin índice global ni techo de tamaño.
- **Fase 2 · Sincronización multiequipo 3-2-1**: Al alternar entre sobremesa y portátil docente, se descartan clientes genéricos sobre .git y se adopta el doble canal (GitHub Privado + rclone RGPD) con un nodo doméstico 24/7 en Docker.
- **Fase 3 · Gobernanza visual (Coordinador)**: Con 50 proyectos ya no bastan las carpetas: nace scan_projects.py para indexar estado, salud Git, actividad de 14 días, tareas prioritarias y prompts CLI en un HTML estático.
- **Fase 4 · Memoria acotada (350 / 400 / 2.000 palabras)**: Contrastando el sistema con Memoria expandida de Juan José de Haro y con las comunidades docentes ChatGPT-IA-edu y Vibe Coding Educativo —y midiendo el workspace real (¡16.000 palabras en un solo proyecto!)—, se incorpora PROFILE.md + notes/INDEX.md, techo automático en la Auditoría y rotación lossless.

## Estado de madurez actual por componente

| Componente | Estado | Evidencia real | Notas / Limitaciones |
| --- | --- | --- | --- |
| Taxonomía plana + PROJECT_STATUS.md con techo | 🟢 Producción consolidada | +50 proyectos indexados, techo auditado automáticamente | Requiere disciplina de archivar en HISTORIC_SESSIONS.md al cierre. |
| Perfil y Notas compartidas (<= 400w) | 🟢 Producción consolidada | ~330 palabras conjuntas sincronizadas por Git | Conviene mover apuntes largos a notes/<tema>.md para no superar 400w. |
| Coordinador del Workspace (scan_projects.py) | 🟢 Producción consolidada | HTML + MD + JSON en ~10 s para +50 repos, 0 dependencias | Estático (solo lectura); las ediciones se delegan al agente CLI. |
| Doble canal GitHub Privado + rclone RGPD | 🟡 En transición operativa | Sincronización diaria estable en PC, portátil y NAS | Conviene migrar a Client ID OAuth propio de Google Cloud durante 2026. |
| Nodo 24/7 Docker + Snapshots Btrfs | 🟢 Producción consolidada | Ciclos cada 15 minutos operativos | Aplicable igualmente a Mini-PC Linux o Raspberry Pi. |
| Visor móvil del Coordinador vía VPN (Tailscale) | 🟢 Producción consolidada | Contenedor nginx:alpine (:ro) en 127.0.0.1 + tailscale serve | Acceso HTTPS privado solo dentro de la tailnet; nunca exponer con funnel. |
| Buscador local de conversaciones (transcript.jsonl) | 🟢 Producción consolidada | Script kit/search_transcripts.py (0 dependencias) | Búsqueda por palabra clave, regex o rol sin cargar conversaciones en el contexto. |

¿Quieres conocer el reparto detallado entre persona e IA por componentes (marco MIAE 2.1), las comunidades docentes o la política de privacidad? Consulta Créditos y transparencia. (credits.md)
