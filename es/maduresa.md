# Proceso Evolutivo, Madurez Actual y Marco MIAE 2.1

> Una arquitectura solo es útil si explica también qué ha fallado por el camino, qué está consolidado en el día a día y qué sigue en fase de exploración.

## Cómo ha evolucionado el sistema (de 2 capas a la arquitectura actual)

- **Fase 1 · Continuidad básica**: Un archivo PROJECT_STATUS.md por proyecto y reglas globales en GEMINI.md. Resuelve la pérdida de contexto dentro de cada proyecto, pero sin índice global ni techo de tamaño.
- **Fase 2 · Sincronización multiequipo 3-2-1**: Al alternar entre sobremesa y portátil docente, se descartan clientes genéricos sobre .git y se adopta el doble canal (GitHub Privado + rclone RGPD) con un nodo doméstico 24/7 en Docker.
- **Fase 3 · Gobernanza visual (Coordinador)**: Con 50 proyectos ya no bastan las carpetas: nace scan_projects.py para indexar estado, salud Git, actividad de 14 días, tareas prioritarias y prompts CLI en un HTML estático.
- **Fase 4 · Memoria acotada (300 / 2.000 palabras)**: Contrastando el sistema con Memoria expandida de Juanjo de Haro y midiendo el workspace real (¡16.000 palabras en un solo proyecto!), se incorpora PROFILE.md + notes/INDEX.md, techo automático en la Auditoría y rotación lossless.

## Estado de madurez actual por componente

| Componente | Estado | Evidencia real | Notas / Limitaciones |
| --- | --- | --- | --- |
| Taxonomía plana + PROJECT_STATUS.md con techo | 🟢 Producción consolidada | 51/51 proyectos indexados, techo auditado automáticamente | Requiere disciplina de archivar en HISTORIC_SESSIONS.md al cierre. |
| Perfil y Notas compartidas (<= 400w) | 🟢 Producción consolidada | 327 palabras conjuntas sincronizadas por Git | Conviene mover apuntes largos a notes/<tema>.md para no superar 400w. |
| Coordinador del Workspace (scan_projects.py) | 🟢 Producción consolidada | HTML + MD + JSON en ~10 s para 51 repos, 0 dependencias | Estático (solo lectura); las ediciones se delegan al agente CLI. |
| Doble canal GitHub Privado + rclone RGPD | 🟡 En transición operativa | Sincronización diaria estable en PC, portátil y NAS | Conviene migrar a Client ID OAuth propio de Google Cloud durante 2026. |
| Nodo 24/7 Docker + Snapshots Btrfs | 🟢 Producción consolidada | Ciclos cada 15 minutos operativos | Aplicable igualmente a Mini-PC Linux o Raspberry Pi. |
| Visor móvil del Coordinador vía VPN (Tailscale) | 🔵 Hoja de ruta | HTML ya adaptado como PWA móvil | Pendiente contenedor nginx solo-lectura expuesto únicamente en red privada. |
| Buscador local de conversaciones (transcript.jsonl) | 🔵 Hoja de ruta | Fase de diseño | Permitirá buscar decisiones antiguas sin cargar conversaciones en el contexto. |

## Declaración de uso de IA según el marco MIAE 2.1

Siguiendo el Marco para la integración de la IA generativa (MIAE 2.1) de Juan José de Haro, declaramos el reparto real del trabajo por componentes y no solo una etiqueta genérica:

- **Nivel 4 · Cocreación (Global)**: La arquitectura nace de la experiencia real de David Cordones operando +50 proyectos, auditada, contrastada y refinada mediante diálogo bidireccional iterativo con el agente (AGY CLI). El autor toma todas las decisiones técnicas, de privacidad, de alcance y de validación.
- **Nivel 4–5 · Supervisión técnica en generación**: La redacción del generador estático, los diagramas vectoriales SVG y la adaptación a los 5 idiomas se han elaborado con asistencia avanzada de IA bajo especificación, revisión, auditoría de privacidad y validación humana final.

MIAE 2.1: https://jjdeharo.github.io/miae/es/
