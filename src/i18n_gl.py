"""Contidos completos en Galego (esquema canónico para build_site.py)."""

DATA = {
    "lang": "gl",
    "lang_name": "Galego",
    "miae_url": "https://jjdeharo.github.io/miae/gl/",
    "ui": {
        "site_title": "Arquitectura de Workspace IA",
        "site_tagline": "Memoria acoutada, coordinador determinista e backup 3-2-1 RGPD para axentes de escritorio",
        "skip_link": "Ir ao contido principal",
        "theme_dark": "Escuro",
        "theme_light": "Claro",
        "copy": "Copiar",
        "copied": "Copiado!",
        "md_link": "Esta páxina en Markdown",
        "llms_link": "Índice para axentes (LLMS.md)",
        "kit_link": "Descargar Kit (.zip)",
        "ver_link": "VERSION.json (v1.0.0)",
        "footer_lic": "Licenza do código: AGPL v3 · Contido: CC BY-SA 4.0",
        "footer_miae": "Elaborado con IA · Nivel 4 do MIAE 2.1 (Cocreación)",
        "footer_credits": "Inspirado no ecosistema de Memoria expandida e no marco MIAE de Juan José de Haro, e contrastado coa comunidade docente.",
        "nav": {
            "index": "Visión xeral",
            "memoria": "Memoria acoutada",
            "coordinador": "Coordinador",
            "sincronitzacio": "Backup 3-2-1 e RGPD",
            "diagnostic": "Autodiagnose e Prompts",
            "maduresa": "Madurez e MIAE",
            "novetats": "Novidades v1.0",
        },
        "demo_title": "Demo Interactiva do Coordinador",
        "demo_banner": "Datos 100% ficticios para probar filtros, lapelas, auditoría de 2.000 palabras e copia de prompt CLI.",
        "demo_back": "Volver a Coordinador",
        "demo_intro": "Fai clic en calquera tarxeta, cambia de lapela ou filtra por estado para ver como goberna +50 proxectos un só ficheiro HTML estático xerado por scan_projects.py.",
        "demo_tab_projects": "📁 Proxectos (10)",
        "demo_tab_tasks": "✅ Tarefas pendentes (21)",
        "demo_tab_activity": "🕒 Actividade 14d (7)",
        "demo_tab_health": "🩺 Auditoría (2)",
        "demo_search_ph": "Buscar proxecto, estado ou tarefa...",
        "demo_f_all": "Estado: Todos",
        "demo_f_recent": "Recentes (<=14d)",
        "demo_f_dirty": "Con cambios Git",
        "demo_f_over": "Supera 2.000 palabras",
        "demo_m_proj": "Proxectos indexados",
        "demo_m_tasks": "Tarefas pendentes [ ]",
        "demo_copy_prompt": "Copiar prompt CLI",
    },
    "svgs": {
        "hero_title": "Blueprint dos 3 piares de Arquitectura de Workspace IA",
        "hero_desc": "Esquema de memoria acoutada en 3 capas, coordinador determinista scan_projects.py e sincronización híbrida 3-2-1 con blindaxe RGPD.",
        "p1_head": "MEMORIA ACOUTADA",
        "p1_l1": "Instrucións fixas (GEMINI/AGENTS)",
        "always": "lido sempre",
        "p1_l2": "PROFILE.md + notes/INDEX.md",
        "shared": "compartido",
        "per_proj": "só proxecto activo",
        "on_demand": "arquivo frío · baixo demanda",
        "p2_head": "COORDINADOR",
        "p2_sub": "Python 3 puro · 0 dependencias",
        "p2_out_title": "Gobernanza determinista",
        "p2_f1": "Semáforo Git e actividade 14d",
        "p2_f2": "Auditoría teito <= 2.000w",
        "p2_f3": "Prompt CLI en 1 clic",
        "p3_head": "BACKUP 3-2-1 RGPD",
        "p3_git": "Código, skills, perfil e notas",
        "p3_rclone": ".env, MCP e datos alumnado (.xlsx/.csv)",
        "p3_nas": "NAS / Mini-PC / RPi cada 15m",
        "hero_footer": "SOBREMESA  <--->  PORTÁTIL (1 clic)  <--->  NODO 24/7 (NAS / Mini-PC / RPi)  <--->  MÓBIL (VPN)",
        "mem_title": "Curva de acumulación de contexto vs teito de 2.000 palabras",
        "mem_desc": "Comparación entre crecemento ilimitado ata 16.000 palabras e rotación lossless a 1.705 palabras.",
        "mem_chart_head": "CASO REAL ANONIMIZADO · CRECEMENTO VS ROTACIÓN",
        "mem_xaxis": "Sesións de traballo acumuladas (33 sesións)",
        "mem_legend": "Terracota: sen teito | Verde: rotación a HISTORIC_SESSIONS.md",
        "mem_stack_head": "AS 3 CAPAS ACTIVAS + ARQUIVO FRÍO",
        "mem_l1": "Regras invariantes de traballo",
        "mem_l2": "Perfil e decisións entre proxectos",
        "mem_l3": "Estado vivo + Checkpoint + [ ]",
        "mem_cold": "Actas antigas · 0 tokens ao arrincar",
        "coord_title": "Pipeline de indexación tripla de scan_projects.py",
        "coord_desc": "Cartafois con prefixos e proxectos locais indexados cara a JSON, Markdown e HTML.",
        "c_in_head": "TAXONOMÍA PLANA (+50 PROX.)",
        "c_extra": "Proxectos locais fóra de Git",
        "c_eng_1": "Parser tolerante Markdown",
        "c_eng_2": "Estado Git + commits 14 días",
        "c_eng_3": "Reconto de palabras (<=2k)",
        "c_eng_4": "Auditoría saúde e prioridades",
        "c_out_json": "Índice estruturado para ferramentas e IA",
        "c_out_md": "Mapa global lixeiro para consultas",
        "c_out_html": "Dashboard interactivo autocontido",
        "sync_title": "Topoloxía híbrida 3-2-1 de dobre canle e devasa RGPD",
        "sync_desc": "Separación física entre canle Git e canle rclone con nodo doméstico 24/7.",
        "s_pc": "SOBREMESA",
        "s_pc_sub": "Axente CLI / IDE · traballo intensivo",
        "s_laptop": "PORTÁTIL",
        "s_laptop_sub": "Mobilidade / aula · mesmo workspace",
        "s_node": "NODO 24/7 (OPCIONAL)",
        "s_node_sub": "NAS Synology/QNAP · Mini-PC · RPi",
        "s_fw_head": "DEVASA RGPD",
        "s_never_git": "NUNCA EN GITHUB",
        "s_gh_1": "Repos privados + públicos (Pages)",
        "s_gh_2": "Preserva espazos/acentos (projects-map)",
        "s_gh_3": "Sincroniza perfil, notas e skills",
        "s_rc_1": "Segredos e ficheiros persoais/escolares",
        "s_rc_2": "Só move ficheiros filtrados (~0,3 s)",
        "s_rc_3": "Exclúe .git e node_modules",
    },
    "diag": {
        "title": "Cuestionario de autodiagnose (7 preguntas)",
        "intro": "Responde segundo a túa organización actual. O cálculo faise 100% no teu navegador (cero datos enviados) e xera unha recomendación modular honesta + un prompt personalizado para o teu axente.",
        "submit": "Calcular valoración e xerar prompt",
        "adopt_heading": "Que che convén adoptar agora",
        "skip_heading": "Que NON precisas aínda (evita a sobreenxeñaría)",
        "prompt_heading": "Prompt xerado á medida para o teu axente",
        "questions": [
            {
                "name": "q_projects",
                "legend": "1. Cantos proxectos ou cartafois activos mantés habitualmente?",
                "options": [
                    ("small", "Entre 1 e 5 proxectos"),
                    ("medium", "Entre 6 e 15 proxectos"),
                    ("large", "Máis de 15 proxectos (ecosistema grande)"),
                ],
            },
            {
                "name": "q_devices",
                "legend": "2. Desde cantos equipos traballas con axentes de IA?",
                "options": [
                    ("single", "1 só ordenador"),
                    ("two", "2 equipos (ex. sobremesa + portátil)"),
                    ("nas", "Varios equipos e quero copia automática 24/7"),
                ],
            },
            {
                "name": "q_privacy",
                "legend": "3. Que tipo de datos sensibles hai dentro dos teus cartafois?",
                "options": [
                    ("public", "Só código ou textos sen datos privados"),
                    ("secrets", "Chaves API, ficheiros .env ou configuracións MCP"),
                    ("rgpd", "Datos persoais ou de alumnado (RGPD: .xlsx, .csv, .db)"),
                ],
            },
            {
                "name": "q_agent",
                "legend": "4. Que ferramenta de IA utilizas principalmente?",
                "options": [
                    ("cli", "Axente de terminal (AGY CLI, Claude Code, Codex, Gemini CLI)"),
                    ("ide", "Editor IA (Cursor, Windsurf, VS Code + axente)"),
                    ("web", "Principalmente chat web (pero quero pasar a axente local)"),
                ],
            },
            {
                "name": "q_memory",
                "legend": "5. Como xestionas hoxe a memoria entre sesións?",
                "options": [
                    ("zero", "Comezo de cero ou volvo explicar o contexto cada vez"),
                    ("single_file", "Teño un ficheiro global de instrucións, pero sen orde por proxecto"),
                    ("bloated", "Xa teño documentos de estado, pero crecen sen límite e ínflanse"),
                ],
            },
            {
                "name": "q_pain",
                "legend": "6. Cal é o teu principal pescozo de botella agora mesmo?",
                "options": [
                    ("context", "Perder o fío dun proxecto dunha semana para outra"),
                    ("governance", "Non saber dunha ollada que teño pendente ou modificado en Git"),
                    ("sync", "Medo a desincronizar equipos ou filtrar datos privados en GitHub"),
                ],
            },
            {
                "name": "q_server",
                "legend": "7. Dispós dalgún hardware aceso 24/7 para copias automáticas?",
                "options": [
                    ("none", "Ningún servidor extra (só PC/portátil e nube)"),
                    ("sbc", "Mini-PC Linux ou Raspberry Pi con SSD"),
                    ("nas", "NAS doméstico (Synology, QNAP, TrueNAS ou similar)"),
                ],
            },
        ],
        "js_i18n": {
            "kitUrl": "https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip",
            "llmsUrl": "https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md",
            "agentLabels": {
                "cli": "axente de terminal (AGY CLI / Claude Code / Codex / Gemini CLI)",
                "ide": "editor IA de escritorio",
                "web": "nova contorna local de axente de escritorio",
            },
            "serverLabels": {
                "none": "sen servidor 24/7 (só sincronización baixo demanda)",
                "sbc": "nodo 24/7 en Mini-PC Linux ou Raspberry Pi",
                "nas": "NAS doméstico 24/7 (Synology/QNAP/TrueNAS con Docker e snapshots)",
            },
            "privacyLabels": {
                "public": "código sen datos sensibles",
                "secrets": "chaves API / .env / MCPs",
                "rgpd": "datos sensibles ou escolares suxeitos ao RGPD (.xlsx/.csv/.db)",
            },
            "levels": {
                "1": {
                    "badge": "NIVEL 1 · ADOPCIÓN PARCIAL LIXEIRA",
                    "title": "Memoria Acoutada en 3 Capas (Sen infraestrutura extra)",
                    "summary": "Con poucos proxectos nun só equipo, a máxima mellora chega ordenando a memoria en 3 capas con teito de 400 / 2.000 palabras. Dáche continuidade inmediata sen engadir ningún script complexo.",
                    "adopt": [
                        "Ficheiro de instrucións fixas (GEMINI.md / CLAUDE.md / AGENTS.md) coa regra do teito.",
                        "PROFILE.md + notes/INDEX.md (<= 400 palabras) compartidos entre todos os proxectos.",
                        "PROJECT_STATUS.md (<= 2.000 palabras) e arquivo HISTORIC_SESSIONS.md baixo demanda.",
                    ],
                    "skip": [
                        "Scripts de sincronización multiequipo e servidor NAS 24/7.",
                        "Mapa complexo de repositorios mentres traballes nunha soa máquina.",
                    ],
                },
                "2": {
                    "badge": "NIVEL 2 · ADOPCIÓN PARCIAL DE GOBERNANZA",
                    "title": "Memoria Acoutada + Coordinador do Workspace (scan_projects.py)",
                    "summary": "O volume de proxectos ou de histórico xa pide visibilidade global. O Coordinador dáche panel HTML, lista global de tarefas [ ], semáforo Git e aviso automático cando un ficheiro supera as 2.000 palabras.",
                    "adopt": [
                        "Todas as pezas do Nivel 1 (3 capas acoutadas e notas compartidas).",
                        "Taxonomía plana por prefixos (EDU -, JOC -, PERS -...) e scan_projects.py.",
                        "Consulta de WORKSPACE_DASHBOARD.md para preguntas globais e botón de prompt CLI.",
                    ],
                    "skip": [
                        "Contedor Docker 24/7 mentres non precises copia desatendida nin acceso multiequipo continuo.",
                    ],
                },
                "3": {
                    "badge": "NIVEL 3 · ADOPCIÓN AVANZADA MULTIEQUIPO E RGPD",
                    "title": "Memoria + Coordinador + Dobre Canle Segura (GitHub Privado + rclone)",
                    "summary": "Traballar en máis dun equipo ou tratar datos sensibles/RGPD esixe separar fisicamente o código dos datos privados desde o primeiro minuto, mantendo unha sincronización fiable en 1 clic.",
                    "adopt": [
                        "Todas as pezas dos Niveis 1 e 2 (memoria acoutada + Coordinador).",
                        "Blindaxe global obrigatoria con .gitignore_global antes de subir ningún repositorio.",
                        "Dobre canle: GitHub Privado con projects-map.json + rclone (con OAuth propio) cara á nube privada.",
                        "Script de sincronización en 1 clic (sync-windows.ps1 ou equivalente) ao cambiar de equipo.",
                    ],
                    "skip": [
                        "Despregamento de NAS ou Mini-PC 24/7 se a sincronización manual en 1 clic xa che cobre o día a día.",
                    ],
                },
                "4": {
                    "badge": "NIVEL 4 · ADOPCIÓN TOTAL (ECOSISTEMA 3-2-1)",
                    "title": "Arquitectura Completa con Nodo Doméstico 24/7 e Snapshots",
                    "summary": "A túa configuración encaixa plenamente coa arquitectura completa en produción: memoria acoutada, gobernanza visual, dobre canle RGPD e un nodo 24/7 (NAS, Mini-PC ou Raspberry Pi) con snapshots inmutables.",
                    "adopt": [
                        "Todas as pezas dos Niveis 1, 2 e 3.",
                        "Nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux ou Raspberry Pi) con sync-nas.sh cada 15 minutos.",
                        "Snapshots Btrfs ou ZFS como defensa fronte a borrados accidentais e ransomware.",
                        "Proxectos domésticos/locais sensibles vinculados ao Coordinador vía extra-projects.json (fóra de Git).",
                    ],
                    "skip": [
                        "Non fai falta montar axentes nocturnos que gasten tokens reescribindo notas: a auditoría determinista de scan_projects.py cobre o control de calidade a custo cero.",
                    ],
                },
            },
            "promptTemplate": (
                "Quero avaliar e implantar o NIVEL {LEVEL_NUM} ({LEVEL_TITLE}) da Arquitectura de Workspace IA na miña contorna.\n"
                "Contexto: traballo con {AGENT}, xestiono {PRIVACY} e o meu escenario de servidor é: {SERVER}.\n\n"
                "Pasos obrigados:\n"
                "1. Le primeiro o índice público {LLMS_URL} e descarga o kit limpo desde {KIT_URL}.\n"
                "2. Le INSTALACIO_IA.md enteiro e audita o meu workspace actual EN MODO LECTURA (sen borrar nin sobrescribir nada).\n"
                "3. Móstrame un resumo curto con: cantos proxectos teño, se algún documento de estado supera as 2.000 palabras, se hai risco de filtrar ficheiros sensibles en Git e o plan exacto para o Nivel {LEVEL_NUM}.\n"
                "4. Agarda pola miña confirmación antes de aplicar ningún cambio e pregúntame só os datos que non poidas deducir."
            ),
        },
    },
    "pages": {
        "index": {
            "meta_title": "Arquitectura de Workspace IA — Memoria, Coordinador e Backup 3-2-1",
            "meta_desc": "Guía técnica e kit replicable para gobernar decenas de proxectos con axentes de IA de escritorio: memoria acoutada, coordinador determinista e sincronización híbrida RGPD.",
            "eyebrow": "ENXEÑARÍA DE WORKSPACE · v1.0.0 · MIAE 2.1 NIVEL 4",
            "h1": "Arquitectura de Workspace para Axentes de IA",
            "lead": "Como pasar de conversas illadas a gobernar máis de 50 proxectos entre sobremesa, portátil e nodo doméstico 24/7: memoria compartida con teito de palabras, panel coordinador sen dependencias e copia 3-2-1 blindada para datos sensibles (RGPD).",
            "cta_diag": "Fai o test de encaixe (7 preguntas)",
            "cta_demo": "Probar demo do Coordinador",
            "cta_kit": "Descargar Kit (.zip)",
            "metrics": [
                ("51", "Proxectos gobernados en produción", ""),
                ("<= 2.000w", "Teito estrito por PROJECT_STATUS.md", "terra"),
                ("-89%", "Aforro de contexto en compactación real", "green"),
                ("0 deps", "Python 3 puro · 100% auditable", ""),
            ],
            "svg_caption": "Figura 1. Blueprint dos tres piares complementarios: Memoria Acoutada (3 capas + arquivo frío), Coordinador Determinista (scan_projects.py) e Sincronización Híbrida 3-2-1 con devasa RGPD.",
            "intro_h2": "Por que esta arquitectura e como complementa «Memoria expandida»",
            "intro_ps": [
                "O ecosistema de <strong>Memoria expandida</strong> de Juan José de Haro resolveu un problema fundamental: evitar a amnesia dos axentes dentro dun ordenador compartindo perfil, notas e wiki entre ferramentas como Antigravity, Claude Code ou Codex.",
                "Cando o volume medra ata decenas de proxectos reais —no meu caso, <strong>51 proxectos activos</strong> entre aplicacións educativas, xogos de aula, automatización doméstica e utilidades persoais traballando con <strong>Antigravity (AGY CLI)</strong>—, aparecen tres retos novos: ficheiros de estado que se inflan ata miles de palabras, perda de visibilidade global sobre centos de tarefas pendentes e o risco crítico de sincronizar equipos sen expoñer nunca datos escolares (RGPD) nin chaves privadas en GitHub.",
                "Esta guía documenta unha arquitectura modular, probada en produción e <strong>agnóstica de ferramenta</strong>: podes aplicala con <strong>AGY CLI, Claude Code, Codex ou Gemini CLI</strong> e adoptar dela só o nivel que realmente precises.",
            ],
            "quick_h2": "Comeza co teu axente en 1 clic",
            "quick_intro": "Copia calquera destas indicacións no teu axente de escritorio. A primeira non modifica nada: só audita o teu equipo e valora se encaixa contigo.",
            "tabs": [
                (
                    "tab-audit",
                    "1. Auditar o meu sistema",
                    "Prompt de auditoría en lectura pura (recomendado para comezar)",
                    "Consulta a arquitectura publicada en https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Audita o meu workspace actual EN MODO SÓ LECTURA (sen crear nin modificar ningún ficheiro):\n"
                    "1) Conta cantos proxectos teño e que tamaño (en palabras) teñen os meus ficheiros de estado ou instrucións.\n"
                    "2) Detecta se teño ficheiros sensibles (.env, .xlsx, .csv, .db) expostos sen .gitignore_global.\n"
                    "3) Valora de xeito honesto cal dos 4 niveis modulares me convén adoptar (Nivel 1, 2, 3 ou 4) e que partes NON preciso.",
                ),
                (
                    "tab-install",
                    "2. Implantar o Kit",
                    "Prompt de implantación modular guiada (v1.0.0)",
                    "Quero implantar a Arquitectura de Workspace IA adaptada a min.\n"
                    "Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, "
                    "descomprímeo nun cartafol temporal, le enteiro INSTALACIO_IA.md e revisa os scripts antes de executar nada.\n"
                    "Pregúntame que nivel modular quero implantar e só os datos que non poidas deducir do meu equipo.",
                ),
                (
                    "tab-update",
                    "3. Comprobar versión",
                    "Prompt de verificación e actualización segura",
                    "Comproba https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json e compárao coa miña instalación local.\n"
                    "Se hai unha versión nova, le novetats.md e ACTUALITZACIO_IA.md, resúmeme os cambios e pídeme confirmación antes de actualizar scripts, conservando intactos o meu perfil, notas e proxectos.",
                ),
            ],
            "pillars_h2": "Explora cada peza da arquitectura",
            "pillars": [
                ("01 · MEMORIA", "Memoria acoutada e notas compartidas", "Regra 350 / 400 / 2.000 palabras, rotación lossless a HISTORIC_SESSIONS.md e por que ter 50 proxectos non multiplica o consumo de contexto.", "memoria.html", ""),
                ("02 · GOBERNANZA", "Coordinador do Workspace (+ Demo)", "Un só script Python sen dependencias xera JSON, Markdown e Dashboard HTML con semáforo Git, auditoría e prompt CLI en 1 clic.", "coordinador.html", ""),
                ("03 · SEGURIDADE", "Sincronización 3-2-1 e blindaxe RGPD", "Dobre canle GitHub Privado + rclone, .gitignore_global, opcións de nodo 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) e snapshots Btrfs/ZFS.", "sincronitzacio.html", "terra"),
                ("04 · DECISIÓN", "Autodiagnose interactiva e Prompts", "Test de 7 preguntas para decidir unha adopción parcial ou total + xerador de prompt á medida para calquera axente de escritorio.", "diagnostic.html", "green"),
            ],
        },
        "memoria": {
            "meta_title": "Memoria Acoutada e Notas Compartidas · Arquitectura de Workspace IA",
            "meta_desc": "Sistema de 3 capas activas con teito de palabras (350 / 400 / 2.000) e arquivo frío baixo demanda para evitar a degradación do contexto.",
            "eyebrow": "PIAR 01 · XESTIÓN DO CONTEXTO",
            "h1": "Memoria Acoutada en 3 Capas e Notas Compartidas",
            "lead": "Ter 50 proxectos non satura a memoria dun axente porque non se len todos á vez. O perigo real é un único PROJECT_STATUS.md que medra sen freo sesión tras sesión.",
            "svg_caption": "Figura 2. Evidencia de auditoría real (proxecto de automatización doméstica anonimizado): a rotación lossless pasou de 16.000 palabras (871 liñas) a 1.705 palabras (-89% de contexto ao abrir sesión), arquivando 14.296 palabras en HISTORIC_SESSIONS.md.",
            "layers_h2": "Anatomía das 3 capas activas + arquivo frío",
            "layers_table_head": ["Capa", "Ficheiros", "Teito", "Cando se le", "Función principal"],
            "layers_rows": [
                ["Capa 1 · Regras fixas", "GEMINI.md / CLAUDE.md / AGENTS.md", "~350 palabras", "Sempre (arrinque)", "Protocolo de continuidade, normas RGPD e regra do teito."],
                ["Capa 2 · Experiencia compartida", "PROFILE.md + notes/INDEX.md", "<= 400 palabras", "Sempre / transversal", "Contorna operativa, ferramentas preferidas e decisións válidas para todos os proxectos."],
                ["Capa 3 · Estado vivo de proxecto", "PROJECT_STATUS.md", "<= 2.000 palabras", "Só ao entrar no proxecto", "Especificacións vixentes, última sesión, Checkpoint exacto e tarefas [ ]."],
                ["Arquivo frío (sen perda)", "HISTORIC_SESSIONS.md", "Sen límite", "Só baixo demanda", "Actas históricas e listas [x] antigas. 0 tokens ao inicio de sesión."],
            ],
            "shared_h2": "Notas compartidas entre proxectos sen duplicacións",
            "shared_ps": [
                "Unha corrección feita traballando nun proxecto (por exemplo: «non propoñas botóns de VS Code porque traballo en CLI», ou «cómpre migrar a OAuth propio para rclone») debe servir para todos os demais proxectos. Iso vive dentro do repositorio central de configuración (<code>workspace-config/</code>) en dous ficheiros ultracurtos: <code>PROFILE.md</code> (~160 palabras) e <code>notes/INDEX.md</code> (~170 palabras).",
                "Cando un apuntamento transversal medra máis alá de 5–8 liñas, extráese a un ficheiro específico dentro de <code>notes/&lt;tema&gt;.md</code> e en <code>INDEX.md</code> só queda unha liña de ligazón. Así o conxunto transversal mantense sempre arredor das <strong>300–400 palabras</strong>.",
            ],
            "case_callout_title": "O caso real das 16.000 palabras (por que fai falta un teito)",
            "case_callout_body": "Ao auditar o noso propio workspace antes de implantar o teito, a media dos 50 proxectos era saudable (1.042 palabras), pero un proxecto moi activo con 33 sesións acumuladas chegara ás <strong>16.000 palabras (871 liñas)</strong> e mesmo contiña tarefas duplicadas literalmente. Ao aplicar a rotación lossless cara a <code>HISTORIC_SESSIONS.md</code>, o ficheiro vivo baixou a <strong>1.705 palabras</strong> conservando o 100% do histórico consultable.",
            "compare_h2": "Rotación determinista vs «Axente do sono» (dreaming nocturno)",
            "compare_ps": [
                "O modelo de <em>Memoria expandida</em> propón un repaso diario con IA que rele conversas e consolida as capas. É unha idea excelente cando se combinan moitas conversas informais.",
                "Na nosa arquitectura orientamos o mantemento de xeito <strong>determinista e a custo cero de tokens</strong>: o axente actualiza <code>PROJECT_STATUS.md</code> ao peche de sesión e <code>scan_projects.py</code> vixía automaticamente se algún proxecto supera as 2.000 palabras, destacándoo na lapela <code>Auditoría</code> e engadindo a instrución de compactación ao botón de prompt CLI. Todo queda baixo supervisión humana directa.",
            ],
        },
        "coordinador": {
            "meta_title": "Coordinador do Workspace · Arquitectura de Workspace IA",
            "meta_desc": "Taxonomía plana por prefixos, script Python sen dependencias e panel HTML/MD/JSON con semáforo Git, auditoría de saúde e demo interactiva.",
            "eyebrow": "PIAR 02 · GOBERNANZA VISUAL E PARA AXENTES",
            "h1": "O Coordinador do Workspace (scan_projects.py)",
            "lead": "Cando xestionas decenas de cartafois, o problema xa non é programar, senón saber que hai a medias, que ten cambios sen subir a Git e que proxecto precisa mantemento documental.",
            "demo_cta_title": "Proba o Coordinador agora mesmo (sen instalar nada)",
            "demo_cta_desc": "Preparamos unha demo interactiva completa con 10 proxectos ficticios (incluído un proxecto que supera as 2.000 palabras, un con cambios Git locais e un de domótica só-local).",
            "demo_cta_btn": "Abrir Demo Interactiva do Coordinador →",
            "svg_caption": "Figura 3. Pipeline de scan_projects.py: escanea a taxonomía plana + extra-projects.json e xera tres saídas sincronizadas para humanos e axentes.",
            "tax_h2": "Taxonomía plana por prefixos (por que non subcartafois profundos)",
            "tax_ps": [
                "En lugar de crear árbores aniñadas (<code>Proxectos/Educacion/CicloSuperior/Mates/...</code>) que alongan as rutas en Windows e dificultan os scripts, todos os proxectos viven nun só nivel con prefixos visuais estándar: <code>EDU -</code>, <code>JOC -</code>, <code>NAS -</code> e <code>PERS -</code>.",
                "Isto garante unha orde alfabética natural no Explorador de ficheiros, rutas curtas para o terminal CLI e categorización automática instantánea dentro do Coordinador.",
            ],
            "features_h2": "Que achega cada saída xerada",
            "features": [
                ("WORKSPACE_INDEX.json", "Base de datos estruturada", "Contén todos os proxectos, contadores de palabras, estado Git, commits dos últimos 14 días, tarefas pendentes e avisos de saúde para calquera automatización ou axente.", ""),
                ("WORKSPACE_DASHBOARD.md", "Mapa global de < 2.000 palabras para a IA", "Permite que o axente responda preguntas transversais («que tarefa prioritaria teño en EDU?») lendo un único ficheiro curto en lugar de abrir 50 cartafois.", "green"),
                ("WORKSPACE_DASHBOARD.html", "Panel interactivo autocontido (PWA)", "4 lapelas (Proxectos, Tarefas pendentes con detección PRIORITARIO, Actividade 14d e Auditoría), barra de progreso, filtro de cambios Git e modo móbil listo para consultar vía VPN.", ""),
                ("extra-projects.json", "Proxectos locais fóra de Git", "Permite indexar cartafois sensibles ou locais (ex. domótica) dentro do mesmo panel coa etiqueta LOCAL, sen forzalos a subir a GitHub nin xerar falsos avisos de auditoría.", "terra"),
            ],
            "cli_h2": "Deseñado para fluxos CLI (sen depender de ningún IDE)",
            "cli_ps": [
                "Cada modal de proxecto inclúe tres accións prácticas para persoas usuarias de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): <strong>Copiar comando cd</strong>, <strong>Copiar ruta</strong> e <strong>Copiar prompt CLI</strong>.",
                "O botón de prompt xera automaticamente un encargo contextual co nome do proxecto, o Checkpoint vixente, a primeira tarefa pendente, os avisos de auditoría e —se supera as 2.000 palabras— a instrución exacta para compactar o histórico cara a <code>HISTORIC_SESSIONS.md</code>.",
            ],
        },
        "sincronitzacio": {
            "meta_title": "Sincronización Multiequipo, Backup 3-2-1 e RGPD · Arquitectura de Workspace IA",
            "meta_desc": "Dobre canle Git + rclone, blindaxe .gitignore_global contra filtracións RGPD e opcións de hardware 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi).",
            "eyebrow": "PIAR 03 · CONTINUIDADE MULTIEQUIPO E PRIVACIDADE",
            "h1": "Sincronización Híbrida, Backup 3-2-1 e Blindaxe RGPD",
            "lead": "Sincronizar cartafois de código con clientes xenéricos de nube (Dropbox, Drive Desktop, Synology Drive) acaba corrompendo repositorios Git. E subir follas de alumnado ou .env a GitHub é inaceptable. A solución é separar fisicamente as dúas canles.",
            "svg_caption": "Figura 4. Dobre canle protexida na orixe por .gitignore_global: o código e a memoria viaxan por Git; os segredos e os datos RGPD viaxan exclusivamente por rclone, apoiados por un nodo 24/7 con snapshots.",
            "rule321_h2": "Como se cumpre a regra 3-2-1",
            "rule321_cards": [
                ("3+ COPIAS", "Sobremesa, Portátil, Nodo 24/7 e Nube", "Ningún equipo individual é un punto único de fallo. Un portátil perdido ou avariado recupérase clonando o mapa de repositorios e baixando a canle privada.", ""),
                ("2 SOPORTES", "Local (NVMe/RAID Btrfs) + Externo", "Discos locais dos ordenadores e RAID do servidor doméstico combinados con almacenamento externo versionado (GitHub Privado + Nube rclone).", "green"),
                ("1 FÓRA DA CASA", "Copia offsite versionada", "Git conserva todo o historial de código e memoria fóra do domicilio; rclone replica os segredos e ficheiros sensibles na nube privada escollida.", "terra"),
            ],
            "hw_h2": "Opcións de hardware para o Nodo 24/7 (non fai falta un NAS caro)",
            "hw_intro": "Na miña contorna en produción utilizo un <strong>NAS doméstico Synology</strong> con Docker e snapshots Btrfs, pero o script <code>sync-nas.sh</code> só precisa Linux, Git, rclone, jq e Python 3. Podes replicalo con calquera destas opcións:",
            "hw_head": ["Opción de hardware", "Consumo / Custo orientativo", "Puntos fortes", "Cando escollela"],
            "hw_rows": [
                ["NAS doméstico (Synology, QNAP, UGREEN, TrueNAS)", "~15–25 W · Custo medio-alto", "RAID redundante, snapshots Btrfs/ZFS nativos, Docker integrado e xestión visual.", "Se xa tes un NAS na casa ou queres almacenamento familiar centralizado (caso real do autor)."],
                ["Mini-PC baixo consumo (Intel N100 / NUC + Linux ou Proxmox)", "~6–12 W · ~150–250 €", "Moi potente para Docker, servizos locais e ZFS/Btrfs, silencioso e ampliable.", "Mellor relación potencia/prezo se montas un servidor doméstico desde cero."],
                ["Raspberry Pi 4 / 5 con SSD USB ou NVMe", "~3–6 W · ~80–130 €", "Consumo mínimo 24/7, suficiente de sobra para Git + rclone + Coordinador cada 15 min.", "Opción máis económica e compacta para ter copia desatendida continua."],
                ["Sen servidor 24/7 (só PC + Portátil)", "0 € extra", "Cero mantemento de servidor: o script en 1 clic sincroniza ao cambiar de equipo.", "Ideal no Nivel 3 se xa tes seguridade abonda con PC + Portátil + GitHub + Nube."],
            ],
            "pitfalls_h2": "4 leccións reais aprendidas en produción",
            "pitfalls": [
                ("Nunca clientes de cartafol sobre .git", "Synology Drive, OneDrive ou Google Drive Desktop xeran conflitos de bloqueo (.git/index.lock) e duplican miles de ficheiros de node_modules. A execución manual en 1 clic nos ordenadores Windows + ciclo cada 15 min no nodo 24/7 evita bloqueos mentres traballas."),
                ("Preservar nomes reais con acentos e espazos (projects-map.json)", "Os slugs de GitHub non admiten acentos nin espazos. Un ficheiro JSON central mapea cada URL de repositorio cara ao nome real de cartafol en todos os equipos, conciliando automaticamente cambios de nome."),
                ("Evitar o «efecto búmerang» ao borrar proxectos", "Se borras un cartafol local sen quitalo de projects-map.json, a seguinte sincronización volverao clonar automaticamente desde GitHub. Cómpre desvinculalo primeiro do mapa."),
                ("Aviso crítico 2026: Client ID OAuth propio en rclone", "O client_id compartido de Google Drive en rclone retírase en 2026. Cómpre crear unha app OAuth propia (gratuíta) en Google Cloud Console en modo Produción, ou ben empregar Nextcloud/WebDAV/S3 privado como destino de rclone."),
            ],
        },
        "diagnostic": {
            "meta_title": "Autodiagnose Interactiva e Prompts · Arquitectura de Workspace IA",
            "meta_desc": "Test de 7 preguntas para valorar a adopción parcial ou total e catálogo de prompts copiables para auditar e implantar a arquitectura con calquera axente.",
            "eyebrow": "AVALIACIÓN MODULAR · PROMPTS LISTOS PARA COPIAR",
            "h1": "Autodiagnose Interactiva e Catálogo de Prompts",
            "lead": "Non todo o mundo precisa un NAS nin 50 repositorios. Responde 7 preguntas rápidas para obter unha valoración honesta do que che encaixa —e do que aforras—, ou utiliza directamente os prompts de auditoría co teu axente.",
            "prompts_h2": "Catálogo de 4 prompts estándar para o teu axente de escritorio",
            "prompts_intro": "Todos os prompts están redactados para funcionar indistintamente con <strong>AGY CLI, Claude Code, Codex, Gemini CLI</strong> ou editores con axente integrado.",
            "prompts": [
                (
                    "p-audit",
                    "Prompt 1 · Auditoría diagnóstica do teu equipo (Só lectura)",
                    "Audita o meu workspace actual EN MODO SÓ LECTURA (non crees nin modifiques ningún ficheiro) tomando como referencia https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Analiza e preséntame unha táboa curta con:\n"
                    "1. Número de cartafois de proxecto e cales teñen documento de estado ou README.\n"
                    "2. Reconto de palabras dos meus ficheiros de instrucións globais e de estado de proxecto (marca os que superen 2.000 palabras).\n"
                    "3. Riscos de privacidade: detecta se existen ficheiros .env, .xlsx, .csv ou .db dentro de cartafois con .git e comproba se teño core.excludesfile configurado.\n"
                    "4. Recomendación honesta de que Nivel (1, 2, 3 ou 4) de Arquitectura de Workspace IA me achega máis valor agora mesmo.",
                ),
                (
                    "p-compact",
                    "Prompt 2 · Compactación lossless dun PROJECT_STATUS.md inflado (> 2.000 palabras)",
                    "Audita o ficheiro PROJECT_STATUS.md deste proxecto e conta cantas palabras ten.\n"
                    "Se supera as 2.000 palabras, aplica unha rotación LOSSLESS (cero perda de información):\n"
                    "1. Move todas as actas de sesións anteriores (agás a última) e listas antigas de tarefas completadas [x] a HISTORIC_SESSIONS.md (ou docs/HISTORIC_SESSIONS.md).\n"
                    "2. Deixa en PROJECT_STATUS.md só: Especificacións vixentes, Estado xeral, Última sesión, Punto exacto onde quedamos, ligazón a HISTORIC_SESSIONS.md e Tarefas pendentes [ ] (eliminando duplicados literais se os hai).\n"
                    "3. Verifica con reconto de palabras que PROJECT_STATUS.md queda por debaixo de 2.000 palabras antes de pechar.",
                ),
                (
                    "p-rgpd",
                    "Prompt 3 · Auditoría de blindaxe RGPD e segredos antes de sincronizar",
                    "Fai unha auditoría de seguridade sobre este workspace antes de configurar ningunha sincronización Git:\n"
                    "1. Comproba se git config --global core.excludesfile apunta a un .gitignore_global válido.\n"
                    "2. Compara as súas regras con https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.\n"
                    "3. Busca en todos os repositorios locais se hai algún ficheiro .env, .xlsx, .csv, .db, .sqlite ou mcp_config.json rastrexado por Git (`git ls-files`).\n"
                    "4. Se atopas riscos, propón o plan de corrección paso a paso sen subir nin borrar nada automaticamente.",
                ),
                (
                    "p-deploy",
                    "Prompt 4 · Implantar o Coordinador (scan_projects.py) no meu workspace",
                    "Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa o código fonte diante de min para confirmar que non ten dependencias externas nin rutas estrañas, gárdao no meu cartafol de scripts do workspace e execútao en local para xerar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md e WORKSPACE_DASHBOARD.html.\n"
                    "Ao rematar, resúmeme os avisos detectados na lapela Auditoría.",
                ),
            ],
        },
        "maduresa": {
            "meta_title": "Evolución, Estado de Madurez e MIAE 2.1 · Arquitectura de Workspace IA",
            "meta_desc": "Relato didáctico da evolución real, matriz honesta de madurez por compoñente e declaración transparente segundo o marco MIAE 2.1.",
            "eyebrow": "TRANSPARENCIA TÉCNICA E PEDAGÓXICA",
            "h1": "Proceso Evolutivo, Madurez Actual e Marco MIAE 2.1",
            "lead": "Unha arquitectura só é útil se explica tamén que fallou polo camiño, que está consolidado no día a día e que continúa en fase de exploración.",
            "journey_h2": "Como evolucionou o sistema (de 2 capas á arquitectura actual)",
            "journey_steps": [
                ("Fase 1 · Continuidade básica", "Un ficheiro PROJECT_STATUS.md por proxecto e regras globais en GEMINI.md. Resolve a perda de contexto dentro de cada proxecto, pero sen índice global nin teito de tamaño."),
                ("Fase 2 · Sincronización multiequipo 3-2-1", "Ao cambiar entre sobremesa e portátil docente, descártanse clientes xenéricos sobre .git e adóptase a dobre canle (GitHub Privado + rclone RGPD) cun nodo doméstico 24/7 en Docker."),
                ("Fase 3 · Gobernanza visual (Coordinador)", "Con 50 proxectos xa non abonda con cartafois: nace scan_projects.py para indexar estado, saúde Git, actividade de 14 días, tarefas prioritarias e prompts CLI nun HTML estático."),
                ("Fase 4 · Memoria acoutada (300 / 2.000 palabras)", "Contrastando o sistema con Memoria expandida de Juanjo de Haro e medindo o workspace real (16.000 palabras nun só proxecto!), incorpórase PROFILE.md + notes/INDEX.md, teito automático na Auditoría e rotación lossless."),
            ],
            "matrix_h2": "Estado de madurez actual por compoñente",
            "matrix_head": ["Compoñente", "Estado", "Evidencia real", "Notas / Limitacións"],
            "matrix_rows": [
                ["Taxonomía plana + PROJECT_STATUS.md con teito", "prod", "51/51 proxectos indexados, teito auditado automaticamente", "Require disciplina de arquivar en HISTORIC_SESSIONS.md ao peche."],
                ["Perfil e Notas compartidas (<= 400w)", "prod", "327 palabras conxuntas sincronizadas por Git", "Convén mover apuntamentos longos a notes/<tema>.md para non superar 400w."],
                ["Coordinador do Workspace (scan_projects.py)", "prod", "HTML + MD + JSON en ~10 s para 51 repos, 0 dependencias", "Estático (só lectura); as edicións deléganse no axente CLI."],
                ["Dobre canle GitHub Privado + rclone RGPD", "wip", "Sincronización diaria estable en PC, portátil e NAS", "Cómpre migrar a Client ID OAuth propio de Google Cloud durante 2026."],
                ["Nodo 24/7 Docker + Snapshots Btrfs", "prod", "Ciclos cada 15 minutos operativos", "Aplicable igualmente a Mini-PC Linux ou Raspberry Pi."],
                ["Visor móbil do Coordinador vía VPN (Tailscale)", "next", "HTML xa adaptado como PWA móbil", "Pendente contedor nginx só-lectura exposto unicamente en rede privada."],
                ["Buscador local de conversas (transcript.jsonl)", "next", "Fase de deseño", "Permitirá buscar decisións antigas sen cargar conversas no contexto."],
            ],
            "status_labels": {
                "prod": "🟢 Produción consolidada",
                "wip": "🟡 En transición operativa",
                "next": "🔵 Folla de ruta",
            },
            "miae_h2": "Declaración de uso de IA segundo o marco MIAE 2.1",
            "miae_intro": "Seguindo o <strong>Marco para a integración da IA xenerativa (MIAE 2.1)</strong> de Juan José de Haro, declaramos a distribución real do traballo por compoñentes e non só unha etiqueta xenérica:",
            "miae_rows": [
                ("Nivel 4 · Cocreación (Global)", "A arquitectura nace da experiencia real de David Cordones operando +50 proxectos, auditada, contrastada e refinada mediante diálogo bidireccional iterativo co axente (AGY CLI). O autor toma todas as decisións técnicas, de privacidade, de alcance e de validación."),
                ("Nivel 4–5 · Supervisión técnica en xeración", "A redacción do xerador estático, os diagramas vectoriais SVG e a adaptación aos 5 idiomas elaboráronse con asistencia avanzada de IA baixo especificación, revisión, auditoría de privacidade e validación humana final."),
            ],
            "miae_link_label": "Consultar o marco oficial MIAE 2.1 →",
        },
        "novetats": {
            "meta_title": "Novidades e Rexistro de Versións · Arquitectura de Workspace IA",
            "meta_desc": "Historial de versións (v1.0.0), control automático mediante VERSION.json e procedemento de actualización segura para axentes.",
            "eyebrow": "CONTROL DE VERSIÓNS · SEMVER",
            "h1": "Rexistro de Novidades e Versións",
            "lead": "Esta guía e o seu kit utilizan versionado semántico (MAJOR.MINOR.PATCH) publicado en VERSION.json para que o teu axente poida comprobar nun segundo se hai melloras dispoñibles.",
            "check_prompt_title": "Prompt rápido para comprobar se tes a última versión",
            "check_prompt_body": "Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json e https://elcordones.github.io/arquitectura-workspace-ia/gl/novetats.md. Dime cal é a última versión publicada, que achega respecto da miña configuración actual e se paga a pena actualizar o meu script scan_projects.py ou os meus modelos.",
            "releases": [
                {
                    "ver": "v1.0.0",
                    "date": "2026-12-07",
                    "title": "Publicación inicial multilingüe e Kit Replicable",
                    "items": [
                        "Publicación completa en 5 idiomas (Catalán, Castelán, Galego, Éuscaro e Inglés) con versión Markdown paralela para axentes (LLMS.md e .md por páxina).",
                        "Especificación da memoria acoutada en 3 capas (350 / 400 / 2.000 palabras) + arquivo frío lossless HISTORIC_SESSIONS.md.",
                        "Publicación de scan_projects.py saneado (0 dependencias) con semáforo Git, actividade 14 días, auditoría do límite de 2.000 palabras, extra-projects.json e botón de prompt CLI.",
                        "Demo interactiva en vivo do Coordinador con 10 proxectos ficticios e Cuestionario de Autodiagnose de 7 preguntas con xerador de prompt á medida.",
                        "Documentación multihardware para o nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi ou modo sen servidor) e declaración transparente MIAE 2.1 Nivel 4.",
                    ],
                }
            ],
        },
    },
}
