# El Coordinador del Workspace (scan_projects.py)

> Quan gestiones desenes de carpetes, el problema ja no és programar, sinó saber què hi ha a mitges, què té canvis sense pujar a Git i quin projecte necessita manteniment documental.

## Taxonomia plana per prefixos (per què no subcarpetes profundes)

En lloc de crear arbres niats (Projectes/Educacio/CicleSuperior/Mates/...) que allarguen les rutes a Windows i dificulten els scripts, tots els projectes viuen en un sol nivell amb prefixos visuals estàndard: EDU -, JOC -, NAS - i PERS -.

Això garanteix ordre alfabètic natural a l'Explorador de fitxers, rutes curtes per al terminal CLI i categorització automàtica instantània dins del Coordinador.

## Què aporta cada sortida generada

- **WORKSPACE_INDEX.json (Base de dades estructurada)**: Conté tots els projectes, comptadors de paraules, estat Git, commits dels darrers 14 dies, tasques pendents i avisos de salut per a qualsevol automatització o agent.
- **WORKSPACE_DASHBOARD.md (Mapa global de < 2.000 paraules per a la IA)**: Permet que l'agent respongui preguntes transversals («quina tasca prioritària tinc a EDU?») llegint un únic fitxer curt en lloc d'obrir 50 carpetes.
- **WORKSPACE_DASHBOARD.html (Panell interactiu autocontingut i adaptat a mòbil)**: 4 pestanyes (Projectes, Tasques pendents amb detecció PRIORITARI, Activitat 14d i Auditoria), barra de progrés, filtre de canvis Git i disseny responsiu llest per consultar des del mòbil via VPN.
- **extra-projects.json (Projectes locals fora de Git)**: Permet indexar carpetes sensibles o locals (ex. domòtica) dins el mateix tauler amb l'etiqueta LOCAL, sense forçar-les a pujar a GitHub ni generar falsos avisos d'auditoria.

## Dissenyat per a fluxos CLI (sense dependre de cap IDE)

Cada modal de projecte inclou tres accions pràctiques per a usuaris de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): Copiar comanda cd, Copiar ruta i Copiar prompt CLI.

El botó de prompt genera automàticament un encàrrec contextual amb el nom del projecte, el Checkpoint vigent, la primera tasca pendent, els avisos d'auditoria i —si supera les 2.000 paraules— la instrucció exacta per compactar l'històric cap a HISTORIC_SESSIONS.md.

## Visor mòbil del Coordinador via VPN privada (Tailscale Serve + nginx només-lectura)

No exposis mai WORKSPACE_DASHBOARD.html a Internet públic (ni amb contrasenya, ni amb tailscale funnel). Al node 24/7, serveix la carpeta del tauler en local amb un contenidor nginx:alpine muntat en mode només-lectura (:ro) i lligat exclusivament a 127.0.0.1.

Tot seguit, publica'l únicament dins la teva xarxa privada (tailnet) amb tailscale serve. Tindràs accés HTTPS des del mòbil o tauleta sense obrir cap port al router i amb zero exposició externa.

### docker-compose.yml (nginx només-lectura) + Tailscale Serve

```yaml
# docker-compose.yml (al node 24/7)
services:
  coordinator-viewer:
    image: nginx:alpine
    restart: unless-stopped
    ports:
      - "127.0.0.1:8088:80"
    volumes:
      - /ruta/al/workspace:/usr/share/nginx/html:ro

# Publicar només dins la tailnet privada (mai funnel):
tailscale serve --bg http://127.0.0.1:8088
```
