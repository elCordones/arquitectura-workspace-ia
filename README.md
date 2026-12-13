<div align="center">
  <img src="assets/favicon.svg" alt="Logo Arquitectura de Workspace IA" width="96" height="96">

  <h1>Arquitectura de Workspace IA</h1>

  <p>
    <strong>Guia tècnica multilingüe (5 idiomes), demo interactiva, autodiagnosi i kit replicable (0 dependències) per governar desenes de projectes amb agents d'IA d'escriptori.</strong>
  </p>

  <p>
    <a href="https://elcordones.github.io/arquitectura-workspace-ia/"><img src="https://img.shields.io/badge/Web-5%20Idiomes%20(GitHub%20Pages)-0f5c6e?style=flat-square&logo=githubpages&logoColor=white" alt="Web 5 Idiomes GitHub Pages"></a>
    <a href="VERSION.json"><img src="https://img.shields.io/badge/Versi%C3%B3-1.3.0-1b6b4a?style=flat-square" alt="Versió 1.3.0"></a>
    <img src="https://img.shields.io/badge/Kit-Python%203%20(0%20deps)-0ea5e9?style=flat-square&logo=python&logoColor=white" alt="Python 3 (0 dependències)">
    <a href="LICENSE"><img src="https://img.shields.io/badge/Codi-AGPL%20v3-f97316?style=flat-square&logo=gnu&logoColor=white" alt="Llicència codi AGPL v3"></a>
    <a href="https://creativecommons.org/licenses/by-sa/4.0/"><img src="https://img.shields.io/badge/Continguts-CC%20BY--SA%204.0-64748b?style=flat-square&logo=creativecommons&logoColor=white" alt="CC BY-SA 4.0"></a>
  </p>

  <p>
    <a href="https://elcordones.github.io/arquitectura-workspace-ia/"><strong>🌐 Obrir la Guia Web</strong></a>
    &nbsp;·&nbsp;
    <a href="https://elcordones.github.io/arquitectura-workspace-ia/ca/demo.html"><strong>🧭 Demo Interactiva</strong></a>
    &nbsp;·&nbsp;
    <a href="kit/arquitectura-workspace-ia-kit.zip"><strong>📦 Descarregar Kit (.zip)</strong></a>
    &nbsp;·&nbsp;
    <a href="LLMS.md"><strong>🤖 Índex LLMS.md</strong></a>
  </p>
</div>

---

## 📸 Vista prèvia de la guia i les eines interactives

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/home-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/home-light.png">
    <img src="docs/screenshots/home-light.png" alt="Portada d'Arquitectura de Workspace IA amb diagrama blueprint" width="100%">
  </picture>
</p>

<table>
  <tr>
    <td width="50%" align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/coordinator-demo-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/coordinator-demo-light.png">
        <img src="docs/screenshots/coordinator-demo-light.png" alt="Demo interactiva del Coordinador del Workspace amb semàfor Git i tasques" width="100%">
      </picture>
      <br>
      <sub><b>Demo interactiva del Coordinador del Workspace (semàfor Git i prompts CLI)</b></sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/diagnostic-quiz-light.png" alt="Qüestionari interactiu d'autodiagnosi de maduresa del workspace" width="100%">
      <br>
      <sub><b>Test interactiu d'autodiagnosi i full de ruta de maduresa</b></sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="docs/screenshots/glossary-popover-light.png" alt="Glossari multinivell amb 33 termes i filtres per nivell i àrea" width="85%">
      <br>
      <sub><b>Glossari docent multinivell (33 termes) amb definicions contextuals in-situ</b></sub>
    </td>
  </tr>
</table>

---

## 🎯 Què és i a qui s'adreça?

**Arquitectura de Workspace IA** documenta una metodologia en producció i ofereix un **kit replicable de codi obert** per organitzar desenes de projectes locals assistits per agents d'IA d'escriptori (**AGY CLI, Claude Code, Codex, Gemini CLI**) sense perdre context entre sessions ni comprometre dades sensibles.

* **Destinataris:** Docents, desenvolupadors independents, coordinacions TIC i usuaris avançats que gestionen múltiples projectes amb agents d'IA en un o diversos equips.
* **Privacitat total (RGPD):** Zero rastrejadors, zero cookies i zero peticions a tercers (fonts `Plus Jakarta Sans` i `JetBrains Mono` en WOFF2 allotjades localment). El kit separa estrictament el codi públic/privat (Git) de les dades personals i secrets (`rclone` + `.gitignore_global`).

---

## 🌍 5 idiomes disponibles (Web + Markdown per a agents)

| Idioma | Codi | Guia Web (HTML) | Versió Markdown per a agents |
| :--- | :---: | :--- | :--- |
| **Català** *(canònic)* | `ca` | [Obrir en català](https://elcordones.github.io/arquitectura-workspace-ia/ca/index.html) | [`ca/index.md`](ca/index.md) |
| **Castellano** | `es` | [Abrir en castellano](https://elcordones.github.io/arquitectura-workspace-ia/es/index.html) | [`es/index.md`](es/index.md) |
| **Galego** | `gl` | [Abrir en galego](https://elcordones.github.io/arquitectura-workspace-ia/gl/index.html) | [`gl/index.md`](gl/index.md) |
| **Euskara** | `eu` | [Ireki euskaraz](https://elcordones.github.io/arquitectura-workspace-ia/eu/index.html) | [`eu/index.md`](eu/index.md) |
| **English** | `en` | [Open in English](https://elcordones.github.io/arquitectura-workspace-ia/en/index.html) | [`en/index.md`](en/index.md) |

---

## ✨ Pilars de l'arquitectura i funcionalitats

* **Memòria acotada en 3 capes + arxiu fred:** Sostres explícits (`350 / <= 400 / <= 2.000` paraules), rotació *lossless* a `HISTORIC_SESSIONS.md`, patró `_privada/PROJECT_STATUS.md` per a repositoris públics i cercador local de transcripcions (`kit/search_transcripts.py`).
* **Coordinador del Workspace (`kit/scan_projects.py`):** Script en Python 3 pur (0 dependències) que genera `WORKSPACE_INDEX.json`, `WORKSPACE_DASHBOARD.md` i un Dashboard HTML interactiu amb semàfor Git, tasques globals `[ ]`, activitat 14 dies, auditoria de salut i prompt CLI en 1 clic.
* **Sincronització híbrida 3-2-1 i blindatge RGPD:** Doble canal (Git + `rclone` protegit per `.gitignore_global`), node 24/7 adaptable (NAS Synology/QNAP/TrueNAS, Mini-PC, Raspberry Pi o operativa sense servidor) i accés mòbil només-lectura per VPN privada (`Tailscale serve`).
* **Glossari multinivell (33 termes) i definicions in-situ:** Cercador i filtres per nivell (*Bàsic / Intermedi / Avançat*) i àrea temàtica, connectat automàticament amb *popovers* contextuals a la primera aparició de cada terme.
* **Preparat per a agents d'IA (`LLMS.md`):** Totes les pàgines es compilen en paral·lel en HTML5 accessible i Markdown net (`/{lang}/*.md`), amb targetes Open Graph localitzades per idioma i mode clar/fosc sense parpelleig 🌓.

---

## 🚀 Guia ràpida d'ús i recompilació

### Opció 1: Consultar la guia i descarregar el kit en línia
1. Obre **[https://elcordones.github.io/arquitectura-workspace-ia/](https://elcordones.github.io/arquitectura-workspace-ia/)** (detecció automàtica d'idioma o selector manual).
2. Descarrega directament el **[Kit replicable (.zip)](kit/arquitectura-workspace-ia-kit.zip)** amb totes les plantilles i scripts en Python 3 pur.

### Opció 2: Recompilació i verificació en local (0 dependències)
1. Clona el repositori:
   ```bash
   git clone https://github.com/elCordones/arquitectura-workspace-ia.git
   cd arquitectura-workspace-ia
   ```
2. Executa el compilador estàtic en Python 3 (regenera els 52 HTML, els 45 MD, el `.zip` del kit i executa les validacions d'enllaços, àncores i privacitat):
   ```bash
   python build_site.py
   ```

---

<details>
<summary><strong>🧱 Arquitectura tècnica i estructura del projecte</strong></summary>

Generador estàtic en **Python 3 pur** (`build_site.py`, zero dependències externes) que produeix un lloc estàtic autoallotjable i auditable de cap a peus.

```text
arquitectura-workspace-ia/
├── build_site.py                   # Compilador estàtic + validador d'enllaços i privacitat
├── src/
│   ├── shell.py                    # Closca HTML, Open Graph per idioma i peu de pàgina
│   ├── i18n_{ca,es,gl,eu,en}.py    # Contingut traduït i validat als 5 idiomes
│   ├── glossary_{ca,es,gl,eu,en}.py# Glossari multinivell (33 termes per idioma)
│   ├── svgs.py                     # Diagrames vectorials blueprint (SVG inline)
│   └── demo_data.py                # Dades fictícies RGPD per a la demo del Coordinador
├── assets/
│   ├── fonts/                      # Plus Jakarta Sans i JetBrains Mono (WOFF2 locals)
│   ├── og/                         # Targetes Open Graph (1200×630) per a cada idioma
│   ├── favicon.svg                 # Logotip vectorial del projecte
│   └── style.css / app.js          # Disseny Editorial Stone + Deep Petrol Teal
├── ca/ es/ gl/ eu/ en/             # 9 pàgines HTML + 9 MD + demo.html per idioma
├── kit/                            # Scripts i plantilles replicables + arxiu .zip
├── LLMS.md                         # Índex estructurat per a agents d'IA
├── VERSION.json                    # Metadades de versió i declaració MIAE 2.1
├── LICENSE                         # Llicència completa GNU AGPL v3
└── docs/screenshots/               # Captures adaptatives clar/fosc
```

</details>

<details>
<summary><strong>📦 Contingut del Kit replicable (<code>kit/</code>)</strong></summary>

* `scan_projects.py` — Coordinador del Workspace (genera índex JSON, tauler Markdown i Dashboard HTML).
* `search_transcripts.py` — Cercador local sobre transcripcions `transcript.jsonl` (0 dependències).
* `gitignore_global.txt` i `rclone-filter.txt` — Regles de blindatge RGPD i exclusió de `_privada/`.
* `PROFILE_TEMPLATE.md`, `NOTES_INDEX_TEMPLATE.md` i `PROJECT_STATUS_TEMPLATE.md` — Plantilles de memòria acotada en 3 capes.
* `sync-windows.ps1` i `sync-nas.sh` — Plantilles de sincronització híbrida 3-2-1.

</details>

---

## 📄 Llicència, autoria i declaració MIAE 2.1

© **David Cordones · 2026**

* **Codi font i scripts:** Llicenciats sota [**GNU AGPL v3**](LICENSE).
* **Continguts i documentació:** Llicenciats sota [**Creative Commons BY-SA 4.0**](https://creativecommons.org/licenses/by-sa/4.0/).
* **Transparència IA (MIAE 2.1):** Declaració completa per components (Nivell 4 en arquitectura/codi i Nivell 5 en traduccions supervisades) disponible a [`ca/credits.html#ia`](https://elcordones.github.io/arquitectura-workspace-ia/ca/credits.html#ia) i [`VERSION.json`](VERSION.json).
