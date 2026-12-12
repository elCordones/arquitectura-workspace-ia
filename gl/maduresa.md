# Proceso Evolutivo e Estado de Madurez Actual

> Unha arquitectura só é útil se explica tamén que fallou polo camiño, que está consolidado no día a día e que continúa en fase de exploración.

## Como evolucionou o sistema (de 2 capas á arquitectura actual)

- **Fase 1 · Continuidade básica**: Un ficheiro PROJECT_STATUS.md por proxecto e regras globais en GEMINI.md. Resolve a perda de contexto dentro de cada proxecto, pero sen índice global nin teito de tamaño.
- **Fase 2 · Sincronización multiequipo 3-2-1**: Ao cambiar entre sobremesa e portátil docente, descártanse clientes xenéricos sobre .git e adóptase a dobre canle (GitHub Privado + rclone RGPD) cun nodo doméstico 24/7 en Docker.
- **Fase 3 · Gobernanza visual (Coordinador)**: Con 50 proxectos xa non abonda con cartafois: nace scan_projects.py para indexar estado, saúde Git, actividade de 14 días, tarefas prioritarias e prompts CLI nun HTML estático.
- **Fase 4 · Memoria acoutada (350 / 400 / 2.000 palabras)**: Contrastando o sistema con Memoria expandida de Juan José de Haro e coas comunidades docentes ChatGPT-IA-edu e Vibe Coding Educativo —e medindo o workspace real (16.000 palabras nun só proxecto!)—, incorpórase PROFILE.md + notes/INDEX.md, teito automático na Auditoría e rotación lossless.

## Estado de madurez actual por compoñente

| Compoñente | Estado | Evidencia real | Notas / Limitacións |
| --- | --- | --- | --- |
| Taxonomía plana + PROJECT_STATUS.md con teito | 🟢 Produción consolidada | +50 proxectos indexados, teito auditado automaticamente | Require disciplina de arquivar en HISTORIC_SESSIONS.md ao peche. |
| Perfil e Notas compartidas (<= 400w) | 🟢 Produción consolidada | ~330 palabras conxuntas sincronizadas por Git | Convén mover apuntamentos longos a notes/<tema>.md para non superar 400w. |
| Coordinador do Workspace (scan_projects.py) | 🟢 Produción consolidada | HTML + MD + JSON en ~10 s para +50 repos, 0 dependencias | Estático (só lectura); as edicións deléganse no axente CLI. |
| Dobre canle GitHub Privado + rclone RGPD | 🟡 En transición operativa | Sincronización diaria estable en PC, portátil e NAS | Cómpre migrar a Client ID OAuth propio de Google Cloud durante 2026. |
| Nodo 24/7 Docker + Snapshots Btrfs | 🟢 Produción consolidada | Ciclos cada 15 minutos operativos | Aplicable igualmente a Mini-PC Linux ou Raspberry Pi. |
| Visor móbil do Coordinador vía VPN (Tailscale) | 🟢 Produción consolidada | Contedor nginx:alpine (:ro) en 127.0.0.1 + tailscale serve | Acceso HTTPS privado só dentro da tailnet; nunca expoñer con funnel. |
| Buscador local de conversas (transcript.jsonl) | 🟢 Produción consolidada | Script kit/search_transcripts.py (0 dependencias) | Procura por palabra clave, regex ou rol sen cargar conversas no contexto. |

Queres coñecer o reparto detallado entre persoa e IA por compoñentes (marco MIAE 2.1), as comunidades docentes ou a política de privacidade? Consulta Créditos e transparencia. (credits.md)
