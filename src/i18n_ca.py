"""Continguts complets en Catala (esquema canonic per a build_site.py)."""

DATA = {
    "lang": "ca",
    "lang_name": "Català",
    "miae_url": "https://jjdeharo.github.io/miae/ca/",
    "ui": {
        "site_title": "Arquitectura de Workspace IA",
        "site_tagline": "Memòria acotada, coordinador determinista i backup 3-2-1 RGPD per a agents d'escriptori",
        "skip_link": "Anar al contingut principal",
        "theme_dark": "Fosc",
        "theme_light": "Clar",
        "copy": "Copia",
        "copied": "Copiat!",
        "md_link": "Aquesta pàgina en Markdown",
        "llms_link": "Índex per a agents (LLMS.md)",
        "kit_link": "Descarregar Kit (.zip)",
        "ver_link": "VERSION.json (v1.0.0)",
        "footer_lic": "Llicència del codi: AGPL v3 · Contingut: CC BY-SA 4.0",
        "footer_miae": "Elaborat amb IA · Nivell 4 del MIAE 2.1 (Cocreació)",
        "footer_credits": "Inspirat en l'ecosistema de Memòria expandida i el marc MIAE de Juan José de Haro, i contrastat amb la comunitat docent.",
        "nav": {
            "index": "Visió general",
            "memoria": "Memòria acotada",
            "coordinador": "Coordinador",
            "sincronitzacio": "Backup 3-2-1 i RGPD",
            "diagnostic": "Autodiagnosi i Prompts",
            "maduresa": "Maduresa i MIAE",
            "novetats": "Novetats v1.0",
        },
        "demo_title": "Demo Interactiva del Coordinador",
        "demo_banner": "Dades 100% fictícies per provar filtres, pestanyes, auditoria de 2.000 paraules i còpia de prompt CLI.",
        "demo_back": "Tornar a Coordinador",
        "demo_intro": "Fes clic en qualsevol targeta, canvia de pestanya o filtra per estat per veure com governa +50 projectes un sol fitxer HTML estàtic generat per scan_projects.py.",
        "demo_tab_projects": "📁 Projectes (10)",
        "demo_tab_tasks": "✅ Tasques pendents (21)",
        "demo_tab_activity": "🕒 Activitat 14d (7)",
        "demo_tab_health": "🩺 Auditoria (2)",
        "demo_search_ph": "Cercar projecte, estat o tasca...",
        "demo_f_all": "Estat: Tots",
        "demo_f_recent": "Recents (<=14d)",
        "demo_f_dirty": "Amb canvis Git",
        "demo_f_over": "Supera 2.000 paraules",
        "demo_m_proj": "Projectes indexats",
        "demo_m_tasks": "Tasques pendents [ ]",
        "demo_copy_prompt": "Copiar prompt CLI",
    },
    "svgs": {
        "hero_title": "Blueprint dels 3 pilars d'Arquitectura de Workspace IA",
        "hero_desc": "Esquema de memòria acotada en 3 capes, coordinador determinista scan_projects.py i sincronització híbrida 3-2-1 amb blindatge RGPD.",
        "p1_head": "MEMÒRIA ACOTADA",
        "p1_l1": "Instruccions fixes (GEMINI/AGENTS)",
        "always": "llegit sempre",
        "p1_l2": "PROFILE.md + notes/INDEX.md",
        "shared": "compartit",
        "per_proj": "només projecte actiu",
        "on_demand": "arxiu fred · sota demanda",
        "p2_head": "COORDINADOR",
        "p2_sub": "Python 3 pur · 0 dependències",
        "p2_out_title": "Governança determinista",
        "p2_f1": "Semàfor Git i activitat 14d",
        "p2_f2": "Auditoria sostre <= 2.000w",
        "p2_f3": "Prompt CLI en 1 clic",
        "p3_head": "BACKUP 3-2-1 RGPD",
        "p3_git": "Codi, skills, perfil i notes",
        "p3_rclone": ".env, MCP i dades alumnat (.xlsx/.csv)",
        "p3_nas": "NAS / Mini-PC / RPi cada 15m",
        "hero_footer": "SOBRETAULA  <--->  PORTÀTIL (1 clic)  <--->  NODE 24/7 (NAS / Mini-PC / RPi)  <--->  MÒBIL (VPN)",
        "mem_title": "Corba d'acumulació de context vs sostre de 2.000 paraules",
        "mem_desc": "Comparació entre creixement il·limitat fins a 16.000 paraules i rotació lossless a 1.705 paraules.",
        "mem_chart_head": "CAS REAL ANONIMITZAT · CREIXEMENT VS ROTACIÓ",
        "mem_xaxis": "Sessions de treball acumulades (33 sessions)",
        "mem_legend": "Terracotta: sense sostre | Verd: rotació a HISTORIC_SESSIONS.md",
        "mem_stack_head": "LES 3 CAPES ACTIVES + ARXIU FRED",
        "mem_l1": "Regles invariants de treball",
        "mem_l2": "Perfil i decisions entre projectes",
        "mem_l3": "Estat viu + Checkpoint + [ ]",
        "mem_cold": "Actes antigues · 0 tokens en arrencar",
        "coord_title": "Pipeline d'indexació triple de scan_projects.py",
        "coord_desc": "Carpetes amb prefixos i projectes locals indexats cap a JSON, Markdown i HTML.",
        "c_in_head": "TAXONOMIA PLANA (+50 PROJ.)",
        "c_extra": "Projectes locals fora de Git",
        "c_eng_1": "Parser tolerant Markdown",
        "c_eng_2": "Estat Git + commits 14 dies",
        "c_eng_3": "Recompte de paraules (<=2k)",
        "c_eng_4": "Auditoria salut i prioritats",
        "c_out_json": "Índex estructurat per a eines i IA",
        "c_out_md": "Mapa global lleuger per a consultes",
        "c_out_html": "Dashboard interactiu autocontingut",
        "sync_title": "Topologia híbrida 3-2-1 de doble canal i tallafocs RGPD",
        "sync_desc": "Separació física entre canal Git i canal rclone amb node domèstic 24/7.",
        "s_pc": "SOBRETAULA",
        "s_pc_sub": "Agent CLI / IDE · treball intensiu",
        "s_laptop": "PORTÀTIL",
        "s_laptop_sub": "Mobilitat / aula · mateix workspace",
        "s_node": "NODE 24/7 (OPCIONAL)",
        "s_node_sub": "NAS Synology/QNAP · Mini-PC · RPi",
        "s_fw_head": "TALLAFOCS RGPD",
        "s_never_git": "MAI A GITHUB",
        "s_gh_1": "Repos privats + públics (Pages)",
        "s_gh_2": "Preserva espais/accents (projects-map)",
        "s_gh_3": "Sincronitza perfil, notes i skills",
        "s_rc_1": "Secrets i fitxers personals/escolars",
        "s_rc_2": "Només mou arxius filtrats (~0,3 s)",
        "s_rc_3": "Exclou .git i node_modules",
    },
    "diag": {
        "title": "Qüestionari d'autodiagnosi (7 preguntes)",
        "intro": "Respon segons la teva organització actual. El càlcul es fa 100% al teu navegador (zero dades enviades) i genera una recomanació modular honesta + un prompt personalitzat per al teu agent.",
        "submit": "Calcular valoració i generar prompt",
        "adopt_heading": "Què et convé adoptar ara",
        "skip_heading": "Què NO et cal encara (evita sobreenginyeria)",
        "prompt_heading": "Prompt generat a mida per al teu agent",
        "questions": [
            {
                "name": "q_projects",
                "legend": "1. Quants projectes o carpetes actives mantens habitualment?",
                "options": [
                    ("small", "Entre 1 i 5 projectes"),
                    ("medium", "Entre 6 i 15 projectes"),
                    ("large", "Més de 15 projectes (ecosistema gran)"),
                ],
            },
            {
                "name": "q_devices",
                "legend": "2. Des de quants equips treballes amb agents d'IA?",
                "options": [
                    ("single", "1 sol ordinador"),
                    ("two", "2 equips (ex. sobretaula + portàtil)"),
                    ("nas", "Diversos equips i vull còpia automàtica 24/7"),
                ],
            },
            {
                "name": "q_privacy",
                "legend": "3. Quin tipus de dades sensibles hi ha dins les teves carpetes?",
                "options": [
                    ("public", "Només codi o textos sense dades privades"),
                    ("secrets", "Claus API, fitxers .env o configuracions MCP"),
                    ("rgpd", "Dades personals o d'alumnat (RGPD: .xlsx, .csv, .db)"),
                ],
            },
            {
                "name": "q_agent",
                "legend": "4. Quina eina d'IA utilitzes principalment?",
                "options": [
                    ("cli", "Agent de terminal (AGY CLI, Claude Code, Codex, Gemini CLI)"),
                    ("ide", "Editor IA (Cursor, Windsurf, VS Code + agent)"),
                    ("web", "Principalment xat web (però vull passar a agent local)"),
                ],
            },
            {
                "name": "q_memory",
                "legend": "5. Com gestiones avui la memòria entre sessions?",
                "options": [
                    ("zero", "Començo de zero o reexplico el context cada cop"),
                    ("single_file", "Tinc un fitxer global d'instruccions, però sense ordre per projecte"),
                    ("bloated", "Ja tinc documents d'estat, però creixen sense límit i s'inflen"),
                ],
            },
            {
                "name": "q_pain",
                "legend": "6. Quin és el teu principal coll d'ampolla ara mateix?",
                "options": [
                    ("context", "Perdre el fil d'un projecte d'una setmana a l'altra"),
                    ("governance", "No saber d'un cop d'ull què tinc pendent o modificat a Git"),
                    ("sync", "Por de desincronitzar equips o filtrar dades privades a GitHub"),
                ],
            },
            {
                "name": "q_server",
                "legend": "7. Disposes d'algun maquinari encès 24/7 per a còpies automàtiques?",
                "options": [
                    ("none", "Cap servidor extra (només PC/portàtil i núvol)"),
                    ("sbc", "Mini-PC Linux o Raspberry Pi amb SSD"),
                    ("nas", "NAS domèstic (Synology, QNAP, TrueNAS o similar)"),
                ],
            },
        ],
        "js_i18n": {
            "kitUrl": "https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip",
            "llmsUrl": "https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md",
            "agentLabels": {
                "cli": "agent de terminal (AGY CLI / Claude Code / Codex / Gemini CLI)",
                "ide": "editor IA d'escriptori",
                "web": "entorn local nou d'agent d'escriptori",
            },
            "serverLabels": {
                "none": "sense servidor 24/7 (només sincronització sota demanda)",
                "sbc": "node 24/7 en Mini-PC Linux o Raspberry Pi",
                "nas": "NAS domèstic 24/7 (Synology/QNAP/TrueNAS amb Docker i snapshots)",
            },
            "privacyLabels": {
                "public": "codi sense dades sensibles",
                "secrets": "claus API / .env / MCPs",
                "rgpd": "dades sensibles o escolars subjectes a RGPD (.xlsx/.csv/.db)",
            },
            "levels": {
                "1": {
                    "badge": "NIVELL 1 · ADOPCIÓ PARCIAL LLEUGERA",
                    "title": "Memòria Acotada en 3 Capes (Sense infraestructura extra)",
                    "summary": "Amb pocs projectes en un sol equip, la màxima millora arriba ordenant la memòria en 3 capes amb sostre de 400 / 2.000 paraules. Et dona continuïtat immediata sense afegir cap script complex.",
                    "adopt": [
                        "Fitxer d'instruccions fixes (GEMINI.md / CLAUDE.md / AGENTS.md) amb la regla del sostre.",
                        "PROFILE.md + notes/INDEX.md (<= 400 paraules) compartits entre tots els projectes.",
                        "PROJECT_STATUS.md (<= 2.000 paraules) i arxiu HISTORIC_SESSIONS.md sota demanda.",
                    ],
                    "skip": [
                        "Scripts de sincronització multi-equip i servidor NAS 24/7.",
                        "Mapa complex de repositoris mentre treballis en una sola màquina.",
                    ],
                },
                "2": {
                    "badge": "NIVELL 2 · ADOPCIÓ PARCIAL DE GOVERNANÇA",
                    "title": "Memòria Acotada + Coordinador del Workspace (scan_projects.py)",
                    "summary": "El volum de projectes o d'històric ja demana visibilitat global. El Coordinador et dona tauler HTML, llista global de tasques [ ], semàfor Git i avís automàtic quan un fitxer supera les 2.000 paraules.",
                    "adopt": [
                        "Totes les peces del Nivell 1 (3 capes acotades i notes compartides).",
                        "Taxonomia plana per prefixos (EDU -, JOC -, PERS -...) i scan_projects.py.",
                        "Consulta de WORKSPACE_DASHBOARD.md per a preguntes globals i botó de prompt CLI.",
                    ],
                    "skip": [
                        "Contenidor Docker 24/7 mentre no necessitis còpia desatesa ni accés multi-equip continu.",
                    ],
                },
                "3": {
                    "badge": "NIVELL 3 · ADOPCIÓ AVANÇADA MULTI-EQUIP I RGPD",
                    "title": "Memòria + Coordinador + Doble Canal Segur (GitHub Privat + rclone)",
                    "summary": "Treballar en més d'un equip o tractar dades sensibles/RGPD exigeix separar físicament el codi de les dades privades des del primer minut, mantenint una sincronització d'1 clic fiable.",
                    "adopt": [
                        "Totes les peces dels Nivells 1 i 2 (memòria acotada + Coordinador).",
                        "Blindatge global obligatori amb .gitignore_global abans de pujar cap repositori.",
                        "Doble canal: GitHub Privat amb projects-map.json + rclone (amb OAuth propi) cap al núvol privat.",
                        "Script de sincronització 1-clic (sync-windows.ps1 o equivalent) en canviar d'equip.",
                    ],
                    "skip": [
                        "Desplegament de NAS o Mini-PC 24/7 si la sincronització manual d'1 clic ja et cobreix el dia a dia.",
                    ],
                },
                "4": {
                    "badge": "NIVELL 4 · ADOPCIÓ TOTAL (ECOSISTEMA 3-2-1)",
                    "title": "Arquitectura Completa amb Node Domèstic 24/7 i Snapshots",
                    "summary": "La teva configuració encaixa plenament amb l'arquitectura completa en producció: memòria acotada, governança visual, doble canal RGPD i un node 24/7 (NAS, Mini-PC o Raspberry Pi) amb snapshots immutables.",
                    "adopt": [
                        "Totes les peces dels Nivells 1, 2 i 3.",
                        "Node 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux o Raspberry Pi) amb sync-nas.sh cada 15 minuts.",
                        "Snapshots Btrfs o ZFS com a defensa davant esborrats accidentals i ransomware.",
                        "Projectes domèstics/locals sensibles vinculats al Coordinador via extra-projects.json (fora de Git).",
                    ],
                    "skip": [
                        "No cal muntar agents nocturns que gastin tokens reescrivint notes: l'auditoria determinista de scan_projects.py cobreix el control de qualitat a cost zero.",
                    ],
                },
            },
            "promptTemplate": (
                "Vull avaluar i implantar el NIVELL {LEVEL_NUM} ({LEVEL_TITLE}) de l'Arquitectura de Workspace IA al meu entorn.\n"
                "Context: treballo amb {AGENT}, gestiono {PRIVACY} i el meu escenari de servidor és: {SERVER}.\n\n"
                "Passos obligats:\n"
                "1. Llegeix primer l'índex públic {LLMS_URL} i descarrega el kit net des de {KIT_URL}.\n"
                "2. Llegeix INSTALACIO_IA.md sencer i audita el meu workspace actual EN MODE LECTURA (sense esborrar ni sobreescriure res).\n"
                "3. Mostra'm un resum curt amb: quants projectes tinc, si algun document d'estat supera 2.000 paraules, si hi ha risc de filtrar fitxers sensibles a Git i el pla exacte per al Nivell {LEVEL_NUM}.\n"
                "4. Espera la meva confirmació abans d'aplicar cap canvi i pregunta'm només les dades que no puguis deduir."
            ),
        },
    },
    "pages": {
        "index": {
            "meta_title": "Arquitectura de Workspace IA — Memòria, Coordinador i Backup 3-2-1",
            "meta_desc": "Guia tècnica i kit replicable per governar desenes de projectes amb agents d'IA d'escriptori: memòria acotada, coordinador determinista i sincronització híbrida RGPD.",
            "eyebrow": "ENGINYERIA DE WORKSPACE · v1.0.0 · MIAE 2.1 NIVELL 4",
            "h1": "Arquitectura de Workspace per a Agents d'IA",
            "lead": "Com passar de converses aïllades a governar més de 50 projectes entre sobretaula, portàtil i node domèstic 24/7: memòria compartida amb sostre de paraules, tauler coordinador sense dependències i còpia 3-2-1 blindada per a dades sensibles (RGPD).",
            "cta_diag": "Fes el test d'encaix (7 preguntes)",
            "cta_demo": "Provar demo del Coordinador",
            "cta_kit": "Descarregar Kit (.zip)",
            "metrics": [
                ("51", "Projectes governats en producció", ""),
                ("<= 2.000w", "Sostre estricte per PROJECT_STATUS.md", "terra"),
                ("-89%", "Estalvi de context en compactació real", "green"),
                ("0 deps", "Python 3 pur · 100% auditable", ""),
            ],
            "svg_caption": "Figura 1. Blueprint dels tres pilars complementaris: Memòria Acotada (3 capes + arxiu fred), Coordinador Determinista (scan_projects.py) i Sincronització Híbrida 3-2-1 amb tallafocs RGPD.",
            "intro_h2": "Per què aquesta arquitectura i com complementa «Memòria expandida»",
            "intro_ps": [
                "L'ecosistema de <strong>Memòria expandida</strong> de Juan José de Haro va resoldre un problema fonamental: evitar l'amnèsia dels agents dins d'un ordinador compartint perfil, notes i wiki entre eines com Antigravity, Claude Code o Codex.",
                "Quan el volum creix fins a desenes de projectes reals —en el meu cas, <strong>51 projectes actius</strong> entre aplicacions educatives, jocs d'aula, automatització domèstica i utilitats personals treballant amb <strong>Antigravity (AGY CLI)</strong>—, apareixen tres reptes nous: fitxers d'estat que s'inflen fins a milers de paraules, pèrdua de visibilitat global sobre centenars de tasques pendents i el risc crític de sincronitzar equips sense exposar mai dades escolars (RGPD) ni claus privades a GitHub.",
                "Aquesta guia documenta una arquitectura modular, provada en producció i <strong>agnòstica d'eina</strong>: pots aplicar-la amb <strong>AGY CLI, Claude Code, Codex o Gemini CLI</strong> i adoptar-ne només el nivell que realment necessitis.",
            ],
            "quick_h2": "Comença amb el teu agent en 1 clic",
            "quick_intro": "Copia qualsevol d'aquestes indicacions al teu agent d'escriptori. La primera no modifica res: només audita el teu equip i valora si t'encaixa.",
            "tabs": [
                (
                    "tab-audit",
                    "1. Auditar el meu sistema",
                    "Prompt d'auditoria en lectura pura (recomanat per començar)",
                    "Consulta l'arquitectura publicada a https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Audita el meu workspace actual EN MODE NOMÉS LECTURA (sense crear ni modificar cap fitxer):\n"
                    "1) Compta quants projectes tinc i quina mida (en paraules) tenen els meus fitxers d'estat o instruccions.\n"
                    "2) Detecta si tinc fitxers sensibles (.env, .xlsx, .csv, .db) exposats sense .gitignore_global.\n"
                    "3) Valora de manera honesta quin dels 4 nivells modulars em convé adoptar (Nivell 1, 2, 3 o 4) i quines parts NO em calen.",
                ),
                (
                    "tab-install",
                    "2. Implantar el Kit",
                    "Prompt d'implantació modular guiada (v1.0.0)",
                    "Vull implantar l'Arquitectura de Workspace IA adaptada a mi.\n"
                    "Descarrega https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, "
                    "descomprimeix-lo en una carpeta temporal, llegeix sencer INSTALACIO_IA.md i revisa els scripts abans d'executar res.\n"
                    "Pregunta'm quin nivell modular vull implantar i només les dades que no puguis deduir del meu equip.",
                ),
                (
                    "tab-update",
                    "3. Comprovar versió",
                    "Prompt de verificació i actualització segura",
                    "Comprova https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i compara'l amb la meva instal·lació local.\n"
                    "Si hi ha una versió nova, llegeix novetats.md i ACTUALITZACIO_IA.md, resumeix-me els canvis i demana'm confirmació abans d'actualitzar scripts, conservant intactes el meu perfil, notes i projectes.",
                ),
            ],
            "pillars_h2": "Explora cada peça de l'arquitectura",
            "pillars": [
                ("01 · MEMÒRIA", "Memòria acotada i notes compartides", "Regla 350 / 400 / 2.000 paraules, rotació lossless a HISTORIC_SESSIONS.md i per què tenir 50 projectes no multiplica el consum de context.", "memoria.html", ""),
                ("02 · GOVERNANÇA", "Coordinador del Workspace (+ Demo)", "Un sol script Python sense dependències genera JSON, Markdown i Dashboard HTML amb semàfor Git, auditoria i prompt CLI en 1 clic.", "coordinador.html", ""),
                ("03 · SEGURETAT", "Sincronització 3-2-1 i blindatge RGPD", "Doble canal GitHub Privat + rclone, .gitignore_global, opcions de node 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) i snapshots Btrfs/ZFS.", "sincronitzacio.html", "terra"),
                ("04 · DECISIÓ", "Autodiagnosi interactiva i Prompts", "Test de 7 preguntes per decidir una adopció parcial o total + generador de prompt a mida per a qualsevol agent d'escriptori.", "diagnostic.html", "green"),
            ],
        },
        "memoria": {
            "meta_title": "Memòria Acotada i Notes Compartides · Arquitectura de Workspace IA",
            "meta_desc": "Sistema de 3 capes actives amb sostre de paraules (350 / 400 / 2.000) i arxiu fred sota demanda per evitar la degradació del context.",
            "eyebrow": "PILAR 01 · GESTIÓ DEL CONTEXT",
            "h1": "Memòria Acotada en 3 Capes i Notes Compartides",
            "lead": "Tenir 50 projectes no satura la memòria d'un agent perquè no es llegeixen tots alhora. El perill real és un únic PROJECT_STATUS.md que creix sense fre sessió rere sessió.",
            "svg_caption": "Figura 2. Evidència d'auditoria real (projecte d'automatització domèstica anonimitzat): la rotació lossless va passar de 16.000 paraules (871 línies) a 1.705 paraules (-89% de context en obrir sessió), arxivant 14.296 paraules a HISTORIC_SESSIONS.md.",
            "layers_h2": "Anatomia de les 3 capes actives + arxiu fred",
            "layers_table_head": ["Capa", "Fitxers", "Sostre", "Quan es llegeix", "Funció principal"],
            "layers_rows": [
                ["Capa 1 · Regles fixes", "GEMINI.md / CLAUDE.md / AGENTS.md", "~350 paraules", "Sempre (arrencada)", "Protocol de continuïtat, normes RGPD i regla del sostre."],
                ["Capa 2 · Experiència compartida", "PROFILE.md + notes/INDEX.md", "<= 400 paraules", "Sempre / transversal", "Entorn operatiu, eines preferides i decisions vàlides per a tots els projectes."],
                ["Capa 3 · Estat viu de projecte", "PROJECT_STATUS.md", "<= 2.000 paraules", "Només en entrar al projecte", "Especificacions vigents, última sessió, Checkpoint exacte i tasques [ ]."],
                ["Arxiu fred (sense pèrdua)", "HISTORIC_SESSIONS.md", "Sense límit", "Només sota demanda", "Actes històriques i llistes [x] antigues. 0 tokens a l'inici de sessió."],
            ],
            "shared_h2": "Notes compartides entre projectes sense duplicacions",
            "shared_ps": [
                "Una correcció feta treballant en un projecte (per exemple: «no proposis botons de VS Code perquè treballo en CLI», o «cal migrar a OAuth propi per a rclone») ha de servir per a tots els altres projectes. Això viu dins del repositori central de configuració (<code>workspace-config/</code>) en dos fitxers ultracurts: <code>PROFILE.md</code> (~160 paraules) i <code>notes/INDEX.md</code> (~170 paraules).",
                "Quan un apunt transversal creix més enllà de 5–8 línies, s'extreu a un fitxer específic dins <code>notes/&lt;tema&gt;.md</code> i a <code>INDEX.md</code> només hi queda una línia d'enllaç. Així el conjunt transversal es manté sempre al voltant de les <strong>300–400 paraules</strong>.",
            ],
            "case_callout_title": "El cas real de les 16.000 paraules (per què cal un sostre)",
            "case_callout_body": "En auditar el nostre propi workspace abans d'implantar el sostre, la mitjana dels 50 projectes era saludable (1.042 paraules), però un projecte molt actiu amb 33 sessions acumulades havia arribat a <strong>16.000 paraules (871 línies)</strong> i fins i tot contenia tasques duplicades literalment. En aplicar la rotació lossless cap a <code>HISTORIC_SESSIONS.md</code>, el fitxer viu va baixar a <strong>1.705 paraules</strong> conservant el 100% de l'històric consultable.",
            "compare_h2": "Rotació determinista vs «Agent del son» (dreaming nocturn)",
            "compare_ps": [
                "El model de <em>Memòria expandida</em> proposa un repàs diari amb IA que rellegeix converses i consolida les capes. És una idea excel·lent quan es combinen moltes converses informals.",
                "En la nostra arquitectura orientem el manteniment de manera <strong>determinista i a cost zero de tokens</strong>: l'agent actualitza <code>PROJECT_STATUS.md</code> al tancament de sessió i <code>scan_projects.py</code> vigila automàticament si cap projecte supera les 2.000 paraules, destacant-lo a la pestanya <code>Auditoria</code> i afegint la instrucció de compactació al botó de prompt CLI. Tot queda sota supervisió humana directa.",
            ],
        },
        "coordinador": {
            "meta_title": "Coordinador del Workspace · Arquitectura de Workspace IA",
            "meta_desc": "Taxonomia plana per prefixos, script Python sense dependències i tauler HTML/MD/JSON amb semàfor Git, auditoria de salut i demo interactiva.",
            "eyebrow": "PILAR 02 · GOVERNANÇA VISUAL I PER A AGENTS",
            "h1": "El Coordinador del Workspace (scan_projects.py)",
            "lead": "Quan gestiones desenes de carpetes, el problema ja no és programar, sinó saber què hi ha a mitges, què té canvis sense pujar a Git i quin projecte necessita manteniment documental.",
            "demo_cta_title": "Prova el Coordinador ara mateix (sense instal·lar res)",
            "demo_cta_desc": "Hem preparat una demo interactiva completa amb 10 projectes ficticis (inclòs un projecte que supera les 2.000 paraules, un amb canvis Git locals i un de domòtica només-local).",
            "demo_cta_btn": "Obrir Demo Interactiva del Coordinador →",
            "svg_caption": "Figura 3. Pipeline de scan_projects.py: escaneja la taxonomia plana + extra-projects.json i genera tres sortides sincronitzades per a humans i agents.",
            "tax_h2": "Taxonomia plana per prefixos (per què no subcarpetes profundes)",
            "tax_ps": [
                "En lloc de crear arbres niats (<code>Projectes/Educacio/CicleSuperior/Mates/...</code>) que allarguen les rutes a Windows i dificulten els scripts, tots els projectes viuen en un sol nivell amb prefixos visuals estàndard: <code>EDU -</code>, <code>JOC -</code>, <code>NAS -</code> i <code>PERS -</code>.",
                "Això garanteix ordre alfabètic natural a l'Explorador de fitxers, rutes curtes per al terminal CLI i categorització automàtica instantània dins del Coordinador.",
            ],
            "features_h2": "Què aporta cada sortida generada",
            "features": [
                ("WORKSPACE_INDEX.json", "Base de dades estructurada", "Conté tots els projectes, comptadors de paraules, estat Git, commits dels darrers 14 dies, tasques pendents i avisos de salut per a qualsevol automatització o agent.", ""),
                ("WORKSPACE_DASHBOARD.md", "Mapa global de < 2.000 paraules per a la IA", "Permet que l'agent respongui preguntes transversals («quina tasca prioritària tinc a EDU?») llegint un únic fitxer curt en lloc d'obrir 50 carpetes.", "green"),
                ("WORKSPACE_DASHBOARD.html", "Panell interactiu autocontingut (PWA)", "4 pestanyes (Projectes, Tasques pendents amb detecció PRIORITARI, Activitat 14d i Auditoria), barra de progrés, filtre de canvis Git i mode mòbil llest per consultar via VPN.", ""),
                ("extra-projects.json", "Projectes locals fora de Git", "Permet indexar carpetes sensibles o locals (ex. domòtica) dins el mateix tauler amb l'etiqueta LOCAL, sense forçar-les a pujar a GitHub ni generar falsos avisos d'auditoria.", "terra"),
            ],
            "cli_h2": "Dissenyat per a fluxos CLI (sense dependre de cap IDE)",
            "cli_ps": [
                "Cada modal de projecte inclou tres accions pràctiques per a usuaris de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): <strong>Copiar comanda cd</strong>, <strong>Copiar ruta</strong> i <strong>Copiar prompt CLI</strong>.",
                "El botó de prompt genera automàticament un encàrrec contextual amb el nom del projecte, el Checkpoint vigent, la primera tasca pendent, els avisos d'auditoria i —si supera les 2.000 paraules— la instrucció exacta per compactar l'històric cap a <code>HISTORIC_SESSIONS.md</code>.",
            ],
        },
        "sincronitzacio": {
            "meta_title": "Sincronització Multi-Equip, Backup 3-2-1 i RGPD · Arquitectura de Workspace IA",
            "meta_desc": "Doble canal Git + rclone, blindatge .gitignore_global contra filtracions RGPD i opcions de maquinari 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi).",
            "eyebrow": "PILAR 03 · CONTINUÏTAT MULTI-EQUIP I PRIVACITAT",
            "h1": "Sincronització Híbrida, Backup 3-2-1 i Blindatge RGPD",
            "lead": "Sincronitzar carpetes de codi amb clients genèrics de núvol (Dropbox, Drive Desktop, Synology Drive) acaba corrompent repositoris Git. I pujar fulls d'alumnat o .env a GitHub és inacceptable. La solució és separar físicament els dos canals.",
            "svg_caption": "Figura 4. Doble canal protegit a l'origen per .gitignore_global: el codi i la memòria viatgen per Git; els secrets i les dades RGPD viatgen exclusivament per rclone, recolzats per un node 24/7 amb snapshots.",
            "rule321_h2": "Com es compleix la regla 3-2-1",
            "rule321_cards": [
                ("3+ CÒPIES", "Sobretaula, Portàtil, Node 24/7 i Núvol", "Cap equip individual és un punt únic de fallada. Un portàtil perdut o avariat es recupera clonant el mapa de repositoris i baixant el canal privat.", ""),
                ("2 SUPORTS", "Local (NVMe/RAID Btrfs) + Extern", "Discos locals dels ordinadors i RAID del servidor domèstic combinats amb emmagatzematge extern versionat (GitHub Privat + Núvol rclone).", "green"),
                ("1 FORA DE CASA", "Còpia offsite versionada", "Git conserva tot l'historial de codi i memòria fora del domicili; rclone replica els secrets i fitxers sensibles al núvol privat triat.", "terra"),
            ],
            "hw_h2": "Opcions de maquinari per al Node 24/7 (no cal un NAS car)",
            "hw_intro": "En el meu entorn en producció utilitzo un <strong>NAS domèstic Synology</strong> amb Docker i snapshots Btrfs, però el script <code>sync-nas.sh</code> només necessita Linux, Git, rclone, jq i Python 3. Pots replicar-lo amb qualsevol d'aquestes opcions:",
            "hw_head": ["Opció de maquinari", "Consum / Cost orientatiu", "Punts forts", "Quan triar-la"],
            "hw_rows": [
                ["NAS domèstic (Synology, QNAP, UGREEN, TrueNAS)", "~15–25 W · Cost mitjà-alt", "RAID redundant, snapshots Btrfs/ZFS natius, Docker integrat i gestió visual.", "Si ja tens un NAS a casa o vols emmagatzematge familiar centralitzat (cas real de l'autor)."],
                ["Mini-PC baix consum (Intel N100 / NUC + Linux o Proxmox)", "~6–12 W · ~150–250 €", "Molt potent per a Docker, serveis locals i ZFS/Btrfs, silenciós i ampliable.", "Millor relació potència/preu si muntes un servidor domèstic des de zero."],
                ["Raspberry Pi 4 / 5 amb SSD USB o NVMe", "~3–6 W · ~80–130 €", "Consum mínim 24/7, suficient de sobres per a Git + rclone + Coordinador cada 15 min.", "Opció més econòmica i compacta per tenir còpia desatesa contínua."],
                ["Sense servidor 24/7 (només PC + Portàtil)", "0 € extra", "Zero manteniment de servidor: el script 1-clic sincronitza en canviar d'equip.", "Ideal al Nivell 3 si ja tens prou seguretat amb PC + Portàtil + GitHub + Núvol."],
            ],
            "pitfalls_h2": "4 lliçons reals après en producció",
            "pitfalls": [
                ("Mai clients de carpeta sobre .git", "Synology Drive, OneDrive o Google Drive Desktop generen conflictes de bloqueig (.git/index.lock) i dupliquen milers de fitxers de node_modules. L'execució manual d'1 clic als ordinadors Windows + cicle cada 15 min al node 24/7 evita bloquejos mentre treballes."),
                ("Preservar noms reals amb accents i espais (projects-map.json)", "Els slugs de GitHub no admeten accents ni espais. Un fitxer JSON central mapeja cada URL de repositori cap al nom real de carpeta en tots els equips, conciliant automàticament canvis de nom."),
                ("Evitar l'«efecte bumerang» en esborrar projectes", "Si esborres una carpeta local sense treure-la de projects-map.json, la següent sincronització la tornarà a clonar automàticament des de GitHub. Cal desvincular-la primer del mapa."),
                ("Avís crític 2026: Client ID OAuth propi a rclone", "El client_id compartit de Google Drive a rclone es retira el 2026. Cal crear una app OAuth pròpia (gratuïta) a Google Cloud Console en mode Producció, o bé fer servir Nextcloud/WebDAV/S3 privat com a destí de rclone."),
            ],
        },
        "diagnostic": {
            "meta_title": "Autodiagnosi Interactiva i Prompts · Arquitectura de Workspace IA",
            "meta_desc": "Test de 7 preguntes per valorar l'adopció parcial o total i catàleg de prompts copiables per auditar i implantar l'arquitectura amb qualsevol agent.",
            "eyebrow": "AVALUACIÓ MODULAR · PROMPTS LLESTOS PER COPIAR",
            "h1": "Autodiagnosi Interactiva i Catàleg de Prompts",
            "lead": "No tothom necessita un NAS ni 50 repositoris. Respon 7 preguntes ràpides per obtenir una valoració honesta de què t'encaixa —i què t'estalvies—, o utilitza directament els prompts d'auditoria amb el teu agent.",
            "prompts_h2": "Catàleg de 4 prompts estàndard per al teu agent d'escriptori",
            "prompts_intro": "Tots els prompts estan redactats per funcionar indistintament amb <strong>AGY CLI, Claude Code, Codex, Gemini CLI</strong> o editors amb agent integrat.",
            "prompts": [
                (
                    "p-audit",
                    "Prompt 1 · Auditoria diagnòstica del teu equip (Només lectura)",
                    "Audita el meu workspace actual EN MODE NOMÉS LECTURA (no creïs ni modifiquis cap fitxer) prenent com a referència https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Analitza i presenta'm una taula curta amb:\n"
                    "1. Nombre de carpetes de projecte i quines tenen document d'estat o README.\n"
                    "2. Recompte de paraules dels meus fitxers d'instruccions globals i d'estat de projecte (marca els que superin 2.000 paraules).\n"
                    "3. Riscos de privacitat: detecta si existeixen fitxers .env, .xlsx, .csv o .db dins carpetes amb .git i comprova si tinc core.excludesfile configurat.\n"
                    "4. Recomanació honesta de quin Nivell (1, 2, 3 o 4) d'Arquitectura de Workspace IA m'aporta més valor ara mateix.",
                ),
                (
                    "p-compact",
                    "Prompt 2 · Compactació lossless d'un PROJECT_STATUS.md inflat (> 2.000 paraules)",
                    "Audita el fitxer PROJECT_STATUS.md d'aquest projecte i compta quantes paraules té.\n"
                    "Si supera les 2.000 paraules, aplica una rotació LOSSLESS (zero pèrdua d'informació):\n"
                    "1. Mou totes les actes de sessions anteriors (excepte la darrera) i llistes antigues de tasques completades [x] a HISTORIC_SESSIONS.md (o docs/HISTORIC_SESSIONS.md).\n"
                    "2. Deixa a PROJECT_STATUS.md només: Especificacions vigents, Estat general, Darrera sessió, Punt exacte on ens hem quedat, enllaç a HISTORIC_SESSIONS.md i Tasques pendents [ ] (eliminant duplicats literals si n'hi ha).\n"
                    "3. Verifica amb recompte de paraules que PROJECT_STATUS.md queda per sota de 2.000 paraules abans de tancar.",
                ),
                (
                    "p-rgpd",
                    "Prompt 3 · Auditoria de blindatge RGPD i secrets abans de sincronitzar",
                    "Fes una auditoria de seguretat sobre aquest workspace abans de configurar cap sincronització Git:\n"
                    "1. Comprova si git config --global core.excludesfile apunta a un .gitignore_global vàlid.\n"
                    "2. Compara les seves regles amb https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.\n"
                    "3. Cerca en tots els repositoris locals si hi ha algun fitxer .env, .xlsx, .csv, .db, .sqlite o mcp_config.json rastrejat per Git (`git ls-files`).\n"
                    "4. Si trobes riscos, proposa el pla de remediació pas a pas sense pujar ni esborrar res automàticament.",
                ),
                (
                    "p-deploy",
                    "Prompt 4 · Implantar el Coordinador (scan_projects.py) al meu workspace",
                    "Descarrega https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa el codi font davant meu per confirmar que no té dependències externes ni rutes estranyes, desa'l a la meva carpeta de scripts del workspace i executa'l en local per generar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md i WORKSPACE_DASHBOARD.html.\n"
                    "En acabar, resumeix-me els avisos detectats a la pestanya Auditoria.",
                ),
            ],
        },
        "maduresa": {
            "meta_title": "Evolució, Estat de Maduresa i MIAE 2.1 · Arquitectura de Workspace IA",
            "meta_desc": "Relat didàctic de l'evolució real, matriu honesta de maduresa per component i declaració transparent segons el marc MIAE 2.1.",
            "eyebrow": "TRANSPARÈNCIA TÈCNICA I PEDAGÒGICA",
            "h1": "Procés Evolutiu, Maduresa Actual i Marc MIAE 2.1",
            "lead": "Una arquitectura només és útil si explica també què ha fallat pel camí, què està consolidat en el dia a dia i què continua en fase d'exploració.",
            "journey_h2": "Com ha evolucionat el sistema (de 2 capes a l'arquitectura actual)",
            "journey_steps": [
                ("Fase 1 · Continuïtat bàsica", "Un fitxer PROJECT_STATUS.md per projecte i regles globals a GEMINI.md. Resol la pèrdua de context dins de cada projecte, però sense índex global ni sostre de mida."),
                ("Fase 2 · Sincronització multi-equip 3-2-1", "En canviar entre sobretaula i portàtil docent, es descarten clients genèrics sobre .git i s'adopta el doble canal (GitHub Privat + rclone RGPD) amb un node domèstic 24/7 en Docker."),
                ("Fase 3 · Governança visual (Coordinador)", "Amb 50 projectes ja no n'hi ha prou amb carpetes: neix scan_projects.py per indexar estat, salut Git, activitat de 14 dies, tasques prioritàries i prompts CLI en un HTML estàtic."),
                ("Fase 4 · Memòria acotada (300 / 2.000 paraules)", "Contrastant el sistema amb Memòria expandida de Juanjo de Haro i mesurant el workspace real (16.000 paraules en un sol projecte!), s'incorpora PROFILE.md + notes/INDEX.md, sostre automàtic a l'Auditoria i rotació lossless."),
            ],
            "matrix_h2": "Estat de maduresa actual per component",
            "matrix_head": ["Component", "Estat", "Evidència real", "Notes / Limitacions"],
            "matrix_rows": [
                ["Taxonomia plana + PROJECT_STATUS.md amb sostre", "prod", "51/51 projectes indexats, sostre auditat automàticament", "Requereix disciplina d'arxivar a HISTORIC_SESSIONS.md al tancament."],
                ["Perfil i Notes compartides (<= 400w)", "prod", "327 paraules conjuntes sincronitzades per Git", "Convé moure apunts llargs a notes/<tema>.md per no superar 400w."],
                ["Coordinador del Workspace (scan_projects.py)", "prod", "HTML + MD + JSON en ~10 s per a 51 repos, 0 dependències", "Estàtic (només lectura); les edicions es deleguen a l'agent CLI."],
                ["Doble canal GitHub Privat + rclone RGPD", "wip", "Sincronització diària estable en PC, portàtil i NAS", "Cal migrar a Client ID OAuth propi de Google Cloud durant el 2026."],
                ["Node 24/7 Docker + Snapshots Btrfs", "prod", "Cicles cada 15 minuts operatius", "Aplicable igualment a Mini-PC Linux o Raspberry Pi."],
                ["Visor mòbil del Coordinador via VPN (Tailscale)", "next", "HTML ja adaptat com a PWA mòbil", "Pendent contenidor nginx només-lectura exposat només a xarxa privada."],
                ["Cercador local de converses (transcript.jsonl)", "next", "Fase de disseny", "Permetrà cercar decisions antigues sense carregar converses al context."],
            ],
            "status_labels": {
                "prod": "🟢 Producció consolidada",
                "wip": "🟡 En transició operativa",
                "next": "🔵 Full de ruta",
            },
            "miae_h2": "Declaració d'ús d'IA segons el marc MIAE 2.1",
            "miae_intro": "Seguint el <strong>Marc per a la integració de la IA generativa (MIAE 2.1)</strong> de Juan José de Haro, declarem el repartiment real del treball per components i no només una etiqueta genèrica:",
            "miae_rows": [
                ("Nivell 4 · Cocreació (Global)", "L'arquitectura neix de l'experiència real de David Cordones operant +50 projectes, auditada, contrastada i refinada mitjançant diàleg bidireccional iteratiu amb l'agent (AGY CLI). L'autor pren totes les decisions tècniques, de privacitat, d'abast i de validació."),
                ("Nivell 4–5 · Supervisió tècnica en generació", "La redacció del generador estàtic, els diagrames vectorials SVG i l'adaptació als 5 idiomes s'han elaborat amb assistència avançada d'IA sota especificació, revisió, auditoria de privacitat i validació humana final."),
            ],
            "miae_link_label": "Consultar el marc oficial MIAE 2.1 →",
        },
        "novetats": {
            "meta_title": "Novetats i Registre de Versions · Arquitectura de Workspace IA",
            "meta_desc": "Historial de versions (v1.0.0), control automàtic mitjançant VERSION.json i procediment d'actualització segura per a agents.",
            "eyebrow": "CONTROL DE VERSIONS · SEMVER",
            "h1": "Registre de Novetats i Versions",
            "lead": "Aquesta guia i el seu kit utilitzen versionat semàntic (MAJOR.MINOR.PATCH) publicat a VERSION.json perquè el teu agent pugui comprovar en un segon si hi ha millores disponibles.",
            "check_prompt_title": "Prompt ràpid per comprovar si tens l'última versió",
            "check_prompt_body": "Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i https://elcordones.github.io/arquitectura-workspace-ia/ca/novetats.md. Digues-me quina és l'última versió publicada, què aporta respecte a la meva configuració actual i si val la pena actualitzar el meu script scan_projects.py o les meves plantilles.",
            "releases": [
                {
                    "ver": "v1.0.0",
                    "date": "2026-12-07",
                    "title": "Publicació inicial multilingüe i Kit Replicable",
                    "items": [
                        "Publicació completa en 5 idiomes (Català, Castellà, Gallec, Euskera i Anglès) amb versió Markdown paral·lela per a agents (LLMS.md i .md per pàgina).",
                        "Especificació de la memòria acotada en 3 capes (350 / 400 / 2.000 paraules) + arxiu fred lossless HISTORIC_SESSIONS.md.",
                        "Publicació de scan_projects.py sanititzat (0 dependències) amb semàfor Git, activitat 14 dies, auditoria del límit de 2.000 paraules, extra-projects.json i botó de prompt CLI.",
                        "Demo interactiva en viu del Coordinador amb 10 projectes ficticis i Qüestionari d'Autodiagnosi de 7 preguntes amb generador de prompt a mida.",
                        "Documentació multi-maquinari per al node 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o mode sense servidor) i declaració transparent MIAE 2.1 Nivell 4.",
                    ],
                }
            ],
        },
    },
}
