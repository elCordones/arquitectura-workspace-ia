# Procés Evolutiu i Estat de Maduresa Actual

> Una arquitectura només és útil si explica també què ha fallat pel camí, què està consolidat en el dia a dia i què continua en fase d'exploració.

## Com ha evolucionat el sistema (de 2 capes a l'arquitectura actual)

- **Fase 1 · Continuïtat bàsica**: Un fitxer PROJECT_STATUS.md per projecte i regles globals a GEMINI.md. Resol la pèrdua de context dins de cada projecte, però sense índex global ni sostre de mida.
- **Fase 2 · Sincronització multi-equip 3-2-1**: En canviar entre sobretaula i portàtil docent, es descarten clients genèrics sobre .git i s'adopta el doble canal (GitHub Privat + rclone RGPD) amb un node domèstic 24/7 en Docker.
- **Fase 3 · Governança visual (Coordinador)**: Amb 50 projectes ja no n'hi ha prou amb carpetes: neix scan_projects.py per indexar estat, salut Git, activitat de 14 dies, tasques prioritàries i prompts CLI en un HTML estàtic.
- **Fase 4 · Memòria acotada (350 / 400 / 2.000 paraules)**: Contrastant el sistema amb Memòria expandida de Juan José de Haro i amb les comunitats docents ChatGPT-IA-edu i Vibe Coding Educativo —i mesurant el workspace real (16.000 paraules en un sol projecte!)—, s'incorpora PROFILE.md + notes/INDEX.md, sostre automàtic a l'Auditoria i rotació lossless.

## Estat de maduresa actual per component

| Component | Estat | Evidència real | Notes / Limitacions |
| --- | --- | --- | --- |
| Taxonomia plana + PROJECT_STATUS.md amb sostre | 🟢 Producció consolidada | +50 projectes indexats, sostre auditat automàticament | Requereix disciplina d'arxivar a HISTORIC_SESSIONS.md al tancament. |
| Perfil i Notes compartides (<= 400w) | 🟢 Producció consolidada | ~330 paraules conjuntes sincronitzades per Git | Convé moure apunts llargs a notes/<tema>.md per no superar 400w. |
| Coordinador del Workspace (scan_projects.py) | 🟢 Producció consolidada | HTML + MD + JSON en ~10 s per a +50 repos, 0 dependències | Estàtic (només lectura); les edicions es deleguen a l'agent CLI. |
| Doble canal GitHub Privat + rclone RGPD | 🟡 En transició operativa | Sincronització diària estable en PC, portàtil i NAS | Cal migrar a Client ID OAuth propi de Google Cloud durant el 2026. |
| Node 24/7 Docker + Snapshots Btrfs | 🟢 Producció consolidada | Cicles cada 15 minuts operatius | Aplicable igualment a Mini-PC Linux o Raspberry Pi. |
| Visor mòbil del Coordinador via VPN (Tailscale) | 🟢 Producció consolidada | Contenidor nginx:alpine (:ro) a 127.0.0.1 + tailscale serve | Accés HTTPS privat només dins la tailnet; mai exposar amb funnel. |
| Cercador local de converses (transcript.jsonl) | 🟢 Producció consolidada | Script kit/search_transcripts.py (0 dependències) | Cerca per paraula clau, regex o rol sense carregar converses al context. |

Vols conèixer el repartiment detallat entre persona i IA per components (marc MIAE 2.1), les comunitats docents o la política de privacitat? Consulta Crèdits i transparència. (credits.md)
