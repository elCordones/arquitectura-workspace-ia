# Procés Evolutiu, Maduresa Actual i Marc MIAE 2.1

> Una arquitectura només és útil si explica també què ha fallat pel camí, què està consolidat en el dia a dia i què continua en fase d'exploració.

## Com ha evolucionat el sistema (de 2 capes a l'arquitectura actual)

- **Fase 1 · Continuïtat bàsica**: Un fitxer PROJECT_STATUS.md per projecte i regles globals a GEMINI.md. Resol la pèrdua de context dins de cada projecte, però sense índex global ni sostre de mida.
- **Fase 2 · Sincronització multi-equip 3-2-1**: En canviar entre sobretaula i portàtil docent, es descarten clients genèrics sobre .git i s'adopta el doble canal (GitHub Privat + rclone RGPD) amb un node domèstic 24/7 en Docker.
- **Fase 3 · Governança visual (Coordinador)**: Amb 50 projectes ja no n'hi ha prou amb carpetes: neix scan_projects.py per indexar estat, salut Git, activitat de 14 dies, tasques prioritàries i prompts CLI en un HTML estàtic.
- **Fase 4 · Memòria acotada (300 / 2.000 paraules)**: Contrastant el sistema amb Memòria expandida de Juanjo de Haro i mesurant el workspace real (16.000 paraules en un sol projecte!), s'incorpora PROFILE.md + notes/INDEX.md, sostre automàtic a l'Auditoria i rotació lossless.

## Estat de maduresa actual per component

| Component | Estat | Evidència real | Notes / Limitacions |
| --- | --- | --- | --- |
| Taxonomia plana + PROJECT_STATUS.md amb sostre | 🟢 Producció consolidada | 51/51 projectes indexats, sostre auditat automàticament | Requereix disciplina d'arxivar a HISTORIC_SESSIONS.md al tancament. |
| Perfil i Notes compartides (<= 400w) | 🟢 Producció consolidada | 327 paraules conjuntes sincronitzades per Git | Convé moure apunts llargs a notes/<tema>.md per no superar 400w. |
| Coordinador del Workspace (scan_projects.py) | 🟢 Producció consolidada | HTML + MD + JSON en ~10 s per a 51 repos, 0 dependències | Estàtic (només lectura); les edicions es deleguen a l'agent CLI. |
| Doble canal GitHub Privat + rclone RGPD | 🟡 En transició operativa | Sincronització diària estable en PC, portàtil i NAS | Cal migrar a Client ID OAuth propi de Google Cloud durant el 2026. |
| Node 24/7 Docker + Snapshots Btrfs | 🟢 Producció consolidada | Cicles cada 15 minuts operatius | Aplicable igualment a Mini-PC Linux o Raspberry Pi. |
| Visor mòbil del Coordinador via VPN (Tailscale) | 🔵 Full de ruta | HTML ja adaptat com a PWA mòbil | Pendent contenidor nginx només-lectura exposat només a xarxa privada. |
| Cercador local de converses (transcript.jsonl) | 🔵 Full de ruta | Fase de disseny | Permetrà cercar decisions antigues sense carregar converses al context. |

## Declaració d'ús d'IA segons el marc MIAE 2.1

Seguint el Marc per a la integració de la IA generativa (MIAE 2.1) de Juan José de Haro, declarem el repartiment real del treball per components i no només una etiqueta genèrica:

- **Nivell 4 · Cocreació (Global)**: L'arquitectura neix de l'experiència real de David Cordones operant +50 projectes, auditada, contrastada i refinada mitjançant diàleg bidireccional iteratiu amb l'agent (AGY CLI). L'autor pren totes les decisions tècniques, de privacitat, d'abast i de validació.
- **Nivell 4–5 · Supervisió tècnica en generació**: La redacció del generador estàtic, els diagrames vectorials SVG i l'adaptació als 5 idiomes s'han elaborat amb assistència avançada d'IA sota especificació, revisió, auditoria de privacitat i validació humana final.

MIAE 2.1: https://jjdeharo.github.io/miae/ca/
