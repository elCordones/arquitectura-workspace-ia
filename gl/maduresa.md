# Proceso Evolutivo, Madurez Actual e Marco MIAE 2.1

> Unha arquitectura só é útil se explica tamén que fallou polo camiño, que está consolidado no día a día e que continúa en fase de exploración.

## Como evolucionou o sistema (de 2 capas á arquitectura actual)

- **Fase 1 · Continuidade básica**: Un ficheiro PROJECT_STATUS.md por proxecto e regras globais en GEMINI.md. Resolve a perda de contexto dentro de cada proxecto, pero sen índice global nin teito de tamaño.
- **Fase 2 · Sincronización multiequipo 3-2-1**: Ao cambiar entre sobremesa e portátil docente, descártanse clientes xenéricos sobre .git e adóptase a dobre canle (GitHub Privado + rclone RGPD) cun nodo doméstico 24/7 en Docker.
- **Fase 3 · Gobernanza visual (Coordinador)**: Con 50 proxectos xa non abonda con cartafois: nace scan_projects.py para indexar estado, saúde Git, actividade de 14 días, tarefas prioritarias e prompts CLI nun HTML estático.
- **Fase 4 · Memoria acoutada (300 / 2.000 palabras)**: Contrastando o sistema con Memoria expandida de Juanjo de Haro e medindo o workspace real (16.000 palabras nun só proxecto!), incorpórase PROFILE.md + notes/INDEX.md, teito automático na Auditoría e rotación lossless.

## Estado de madurez actual por compoñente

| Compoñente | Estado | Evidencia real | Notas / Limitacións |
| --- | --- | --- | --- |
| Taxonomía plana + PROJECT_STATUS.md con teito | 🟢 Produción consolidada | 51/51 proxectos indexados, teito auditado automaticamente | Require disciplina de arquivar en HISTORIC_SESSIONS.md ao peche. |
| Perfil e Notas compartidas (<= 400w) | 🟢 Produción consolidada | 327 palabras conxuntas sincronizadas por Git | Convén mover apuntamentos longos a notes/<tema>.md para non superar 400w. |
| Coordinador do Workspace (scan_projects.py) | 🟢 Produción consolidada | HTML + MD + JSON en ~10 s para 51 repos, 0 dependencias | Estático (só lectura); as edicións deléganse no axente CLI. |
| Dobre canle GitHub Privado + rclone RGPD | 🟡 En transición operativa | Sincronización diaria estable en PC, portátil e NAS | Cómpre migrar a Client ID OAuth propio de Google Cloud durante 2026. |
| Nodo 24/7 Docker + Snapshots Btrfs | 🟢 Produción consolidada | Ciclos cada 15 minutos operativos | Aplicable igualmente a Mini-PC Linux ou Raspberry Pi. |
| Visor móbil do Coordinador vía VPN (Tailscale) | 🔵 Folla de ruta | HTML xa adaptado como PWA móbil | Pendente contedor nginx só-lectura exposto unicamente en rede privada. |
| Buscador local de conversas (transcript.jsonl) | 🔵 Folla de ruta | Fase de deseño | Permitirá buscar decisións antigas sen cargar conversas no contexto. |

## Declaración de uso de IA segundo o marco MIAE 2.1

Seguindo o Marco para a integración da IA xenerativa (MIAE 2.1) de Juan José de Haro, declaramos a distribución real do traballo por compoñentes e non só unha etiqueta xenérica:

- **Nivel 4 · Cocreación (Global)**: A arquitectura nace da experiencia real de David Cordones operando +50 proxectos, auditada, contrastada e refinada mediante diálogo bidireccional iterativo co axente (AGY CLI). O autor toma todas as decisións técnicas, de privacidade, de alcance e de validación.
- **Nivel 4–5 · Supervisión técnica en xeración**: A redacción do xerador estático, os diagramas vectoriais SVG e a adaptación aos 5 idiomas elaboráronse con asistencia avanzada de IA baixo especificación, revisión, auditoría de privacidade e validación humana final.

MIAE 2.1: https://jjdeharo.github.io/miae/gl/
