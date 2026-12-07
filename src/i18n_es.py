"""Contenidos completos en Castellano (esquema canónico para build_site.py)."""

DATA = {
    "lang": "es",
    "lang_name": "Castellano",
    "miae_url": "https://jjdeharo.github.io/miae/es/",
    "ui": {
        "site_title": "Arquitectura de Workspace IA",
        "site_tagline": "Memoria acotada, coordinador determinista y backup 3-2-1 RGPD para agentes de escritorio",
        "skip_link": "Ir al contenido principal",
        "theme_dark": "Oscuro",
        "theme_light": "Claro",
        "copy": "Copiar",
        "copied": "¡Copiado!",
        "md_link": "Esta página en Markdown",
        "llms_link": "Índice para agentes (LLMS.md)",
        "kit_link": "Descargar Kit (.zip)",
        "ver_link": "VERSION.json (v1.0.0)",
        "footer_lic": "Licencia del código: AGPL v3 · Contenido: CC BY-SA 4.0",
        "footer_miae": "Elaborado con IA · Nivel 4 del MIAE 2.1 (Cocreación)",
        "footer_credits": "Inspirado en el ecosistema de Memoria expandida y el marco MIAE de Juan José de Haro, y contrastado con la comunidad docente.",
        "nav": {
            "index": "Visión general",
            "memoria": "Memoria acotada",
            "coordinador": "Coordinador",
            "sincronitzacio": "Backup 3-2-1 y RGPD",
            "diagnostic": "Autodiagnóstico y Prompts",
            "maduresa": "Madurez y MIAE",
            "novetats": "Novedades v1.0",
        },
        "demo_title": "Demo Interactiva del Coordinador",
        "demo_banner": "Datos 100% ficticios para probar filtros, pestañas, auditoría de 2.000 palabras y copia de prompt CLI.",
        "demo_back": "Volver a Coordinador",
        "demo_intro": "Haz clic en cualquier tarjeta, cambia de pestaña o filtra por estado para ver cómo gobierna +50 proyectos un solo archivo HTML estático generado por scan_projects.py.",
        "demo_tab_projects": "📁 Proyectos (10)",
        "demo_tab_tasks": "✅ Tareas pendientes (21)",
        "demo_tab_activity": "🕒 Actividad 14d (7)",
        "demo_tab_health": "🩺 Auditoría (2)",
        "demo_search_ph": "Buscar proyecto, estado o tarea...",
        "demo_f_all": "Estado: Todos",
        "demo_f_recent": "Recientes (<=14d)",
        "demo_f_dirty": "Con cambios Git",
        "demo_f_over": "Supera 2.000 palabras",
        "demo_m_proj": "Proyectos indexados",
        "demo_m_tasks": "Tareas pendientes [ ]",
        "demo_copy_prompt": "Copiar prompt CLI",
    },
    "svgs": {
        "hero_title": "Blueprint de los 3 pilares de Arquitectura de Workspace IA",
        "hero_desc": "Esquema de memoria acotada en 3 capas, coordinador determinista scan_projects.py y sincronización híbrida 3-2-1 con blindaje RGPD.",
        "p1_head": "MEMORIA ACOTADA",
        "p1_l1": "Instrucciones fijas (GEMINI/AGENTS)",
        "always": "leído siempre",
        "p1_l2": "PROFILE.md + notes/INDEX.md",
        "shared": "compartido",
        "per_proj": "solo proyecto activo",
        "on_demand": "archivo frío · bajo demanda",
        "p2_head": "COORDINADOR",
        "p2_sub": "Python 3 puro · 0 dependencias",
        "p2_out_title": "Gobernanza determinista",
        "p2_f1": "Semáforo Git y actividad 14d",
        "p2_f2": "Auditoría techo <= 2.000w",
        "p2_f3": "Prompt CLI en 1 clic",
        "p3_head": "BACKUP 3-2-1 RGPD",
        "p3_git": "Código, skills, perfil y notas",
        "p3_rclone": ".env, MCP y datos alumnado (.xlsx/.csv)",
        "p3_nas": "NAS / Mini-PC / RPi cada 15m",
        "hero_footer": "SOBREMESA  <--->  PORTÁTIL (1 clic)  <--->  NODO 24/7 (NAS / Mini-PC / RPi)  <--->  MÓVIL (VPN)",
        "mem_title": "Curva de acumulación de contexto frente al techo de 2.000 palabras",
        "mem_desc": "Comparación entre crecimiento ilimitado hasta 16.000 palabras y rotación lossless a 1.705 palabras.",
        "mem_chart_head": "CASO REAL ANONIMIZADO · CRECIMIENTO VS ROTACIÓN",
        "mem_xaxis": "Sesiones de trabajo acumuladas (33 sesiones)",
        "mem_legend": "Terracota: sin techo | Verde: rotación a HISTORIC_SESSIONS.md",
        "mem_stack_head": "LAS 3 CAPAS ACTIVAS + ARCHIVO FRÍO",
        "mem_l1": "Reglas invariantes de trabajo",
        "mem_l2": "Perfil y decisiones entre proyectos",
        "mem_l3": "Estado vivo + Checkpoint + [ ]",
        "mem_cold": "Actas antiguas · 0 tokens al arrancar",
        "coord_title": "Pipeline de indexación triple de scan_projects.py",
        "coord_desc": "Carpetas con prefijos y proyectos locales indexados hacia JSON, Markdown y HTML.",
        "c_in_head": "TAXONOMÍA PLANA (+50 PROY.)",
        "c_extra": "Proyectos locales fuera de Git",
        "c_eng_1": "Parser tolerante Markdown",
        "c_eng_2": "Estado Git + commits 14 días",
        "c_eng_3": "Recuento de palabras (<=2k)",
        "c_eng_4": "Auditoría salud y prioridades",
        "c_out_json": "Índice estructurado para herramientas e IA",
        "c_out_md": "Mapa global ligero para consultas",
        "c_out_html": "Dashboard interactivo autocontenido",
        "sync_title": "Topología híbrida 3-2-1 de doble canal y cortafuegos RGPD",
        "sync_desc": "Separación física entre canal Git y canal rclone con nodo doméstico 24/7.",
        "s_pc": "SOBREMESA",
        "s_pc_sub": "Agente CLI / IDE · trabajo intensivo",
        "s_laptop": "PORTÁTIL",
        "s_laptop_sub": "Movilidad / aula · mismo workspace",
        "s_node": "NODO 24/7 (OPCIONAL)",
        "s_node_sub": "NAS Synology/QNAP · Mini-PC · RPi",
        "s_fw_head": "CORTAFUEGOS RGPD",
        "s_never_git": "NUNCA EN GITHUB",
        "s_gh_1": "Repos privados + públicos (Pages)",
        "s_gh_2": "Preserva espacios/tildes (projects-map)",
        "s_gh_3": "Sincroniza perfil, notas y skills",
        "s_rc_1": "Secretos y archivos personales/escolares",
        "s_rc_2": "Solo mueve archivos filtrados (~0,3 s)",
        "s_rc_3": "Excluye .git y node_modules",
    },
    "diag": {
        "title": "Cuestionario de autodiagnóstico (7 preguntas)",
        "intro": "Responde según tu organización actual. El cálculo se hace 100% en tu navegador (cero datos enviados) y genera una recomendación modular honesta + un prompt personalizado para tu agente.",
        "submit": "Calcular valoración y generar prompt",
        "adopt_heading": "Qué te conviene adoptar ahora",
        "skip_heading": "Qué NO necesitas todavía (evita sobreingeniería)",
        "prompt_heading": "Prompt generado a medida para tu agente",
        "questions": [
            {
                "name": "q_projects",
                "legend": "1. ¿Cuántos proyectos o carpetas activas mantienes habitualmente?",
                "options": [
                    ("small", "Entre 1 y 5 proyectos"),
                    ("medium", "Entre 6 y 15 proyectos"),
                    ("large", "Más de 15 proyectos (ecosistema grande)"),
                ],
            },
            {
                "name": "q_devices",
                "legend": "2. ¿Desde cuántos equipos trabajas con agentes de IA?",
                "options": [
                    ("single", "1 solo ordenador"),
                    ("two", "2 equipos (ej. sobremesa + portátil)"),
                    ("nas", "Varios equipos y quiero copia automática 24/7"),
                ],
            },
            {
                "name": "q_privacy",
                "legend": "3. ¿Qué tipo de datos sensibles hay dentro de tus carpetas?",
                "options": [
                    ("public", "Solo código o textos sin datos privados"),
                    ("secrets", "Claves API, archivos .env o configuraciones MCP"),
                    ("rgpd", "Datos personales o de alumnado (RGPD: .xlsx, .csv, .db)"),
                ],
            },
            {
                "name": "q_agent",
                "legend": "4. ¿Qué herramienta de IA utilizas principalmente?",
                "options": [
                    ("cli", "Agente de terminal (AGY CLI, Claude Code, Codex, Gemini CLI)"),
                    ("ide", "Editor IA (Cursor, Windsurf, VS Code + agente)"),
                    ("web", "Principalmente chat web (pero quiero pasar a agente local)"),
                ],
            },
            {
                "name": "q_memory",
                "legend": "5. ¿Cómo gestionas hoy la memoria entre sesiones?",
                "options": [
                    ("zero", "Empiezo de cero o vuelvo a explicar el contexto cada vez"),
                    ("single_file", "Tengo un archivo global de instrucciones, pero sin orden por proyecto"),
                    ("bloated", "Ya tengo documentos de estado, pero crecen sin límite y se inflan"),
                ],
            },
            {
                "name": "q_pain",
                "legend": "6. ¿Cuál es tu principal cuello de botella ahora mismo?",
                "options": [
                    ("context", "Perder el hilo de un proyecto de una semana para otra"),
                    ("governance", "No saber de un vistazo qué tengo pendiente o modificado en Git"),
                    ("sync", "Miedo a desincronizar equipos o filtrar datos privados en GitHub"),
                ],
            },
            {
                "name": "q_server",
                "legend": "7. ¿Dispones de algún hardware encendido 24/7 para copias automáticas?",
                "options": [
                    ("none", "Ningún servidor extra (solo PC/portátil y nube)"),
                    ("sbc", "Mini-PC Linux o Raspberry Pi con SSD"),
                    ("nas", "NAS doméstico (Synology, QNAP, TrueNAS o similar)"),
                ],
            },
        ],
        "js_i18n": {
            "kitUrl": "https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip",
            "llmsUrl": "https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md",
            "agentLabels": {
                "cli": "un agente de terminal (AGY CLI / Claude Code / Codex / Gemini CLI)",
                "ide": "un editor IA de escritorio",
                "web": "un entorno local nuevo de agente de escritorio",
            },
            "serverLabels": {
                "none": "sin servidor 24/7 (solo sincronización bajo demanda)",
                "sbc": "nodo 24/7 en Mini-PC Linux o Raspberry Pi",
                "nas": "NAS doméstico 24/7 (Synology/QNAP/TrueNAS con Docker y snapshots)",
            },
            "privacyLabels": {
                "public": "código sin datos sensibles",
                "secrets": "claves API / .env / MCPs",
                "rgpd": "datos sensibles o escolares sujetos a RGPD (.xlsx/.csv/.db)",
            },
            "levels": {
                "1": {
                    "badge": "NIVEL 1 · ADOPCIÓN PARCIAL LIGERA",
                    "title": "Memoria Acotada en 3 Capas (Sin infraestructura extra)",
                    "summary": "Con pocos proyectos en un solo equipo, la mayor mejora llega ordenando la memoria en 3 capas con techo de 400 / 2.000 palabras. Te da continuidad inmediata sin añadir ningún script complejo.",
                    "adopt": [
                        "Archivo de instrucciones fijas (GEMINI.md / CLAUDE.md / AGENTS.md) con la regla del techo.",
                        "PROFILE.md + notes/INDEX.md (<= 400 palabras) compartidos entre todos los proyectos.",
                        "PROJECT_STATUS.md (<= 2.000 palabras) y archivo HISTORIC_SESSIONS.md bajo demanda.",
                    ],
                    "skip": [
                        "Scripts de sincronización multiequipo y servidor NAS 24/7.",
                        "Mapa complejo de repositorios mientras trabajes en una sola máquina.",
                    ],
                },
                "2": {
                    "badge": "NIVEL 2 · ADOPCIÓN PARCIAL DE GOBERNANZA",
                    "title": "Memoria Acotada + Coordinador del Workspace (scan_projects.py)",
                    "summary": "El volumen de proyectos o de histórico ya exige visibilidad global. El Coordinador te da panel HTML, lista global de tareas [ ], semáforo Git y aviso automático cuando un archivo supera las 2.000 palabras.",
                    "adopt": [
                        "Todas las piezas del Nivel 1 (3 capas acotadas y notas compartidas).",
                        "Taxonomía plana por prefijos (EDU -, JOC -, PERS -...) y scan_projects.py.",
                        "Consulta de WORKSPACE_DASHBOARD.md para preguntas globales y botón de prompt CLI.",
                    ],
                    "skip": [
                        "Contenedor Docker 24/7 mientras no necesites copia desatendida ni acceso multiequipo continuo.",
                    ],
                },
                "3": {
                    "badge": "NIVEL 3 · ADOPCIÓN AVANZADA MULTIEQUIPO Y RGPD",
                    "title": "Memoria + Coordinador + Doble Canal Seguro (GitHub Privado + rclone)",
                    "summary": "Trabajar en más de un equipo o tratar datos sensibles/RGPD exige separar físicamente el código de los datos privados desde el primer minuto, manteniendo una sincronización en 1 clic fiable.",
                    "adopt": [
                        "Todas las piezas de los Niveles 1 y 2 (memoria acotada + Coordinador).",
                        "Blindaje global obligatorio con .gitignore_global antes de subir ningún repositorio.",
                        "Doble canal: GitHub Privado con projects-map.json + rclone (con OAuth propio) hacia la nube privada.",
                        "Script de sincronización en 1 clic (sync-windows.ps1 o equivalente) al cambiar de equipo.",
                    ],
                    "skip": [
                        "Despliegue de NAS o Mini-PC 24/7 si la sincronización manual en 1 clic ya cubre tu día a día.",
                    ],
                },
                "4": {
                    "badge": "NIVEL 4 · ADOPCIÓN TOTAL (ECOSISTEMA 3-2-1)",
                    "title": "Arquitectura Completa con Nodo Doméstico 24/7 y Snapshots",
                    "summary": "Tu configuración encaja plenamente con la arquitectura completa en producción: memoria acotada, gobernanza visual, doble canal RGPD y un nodo 24/7 (NAS, Mini-PC o Raspberry Pi) con snapshots inmutables.",
                    "adopt": [
                        "Todas las piezas de los Niveles 1, 2 y 3.",
                        "Nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux o Raspberry Pi) con sync-nas.sh cada 15 minutos.",
                        "Snapshots Btrfs o ZFS como defensa frente a borrados accidentales y ransomware.",
                        "Proyectos domésticos/locales sensibles vinculados al Coordinador vía extra-projects.json (fuera de Git).",
                    ],
                    "skip": [
                        "No hace falta montar agentes nocturnos que gasten tokens reescribiendo notas: la auditoría determinista de scan_projects.py cubre el control de calidad a coste cero.",
                    ],
                },
            },
            "promptTemplate": (
                "Quiero evaluar e implantar el NIVEL {LEVEL_NUM} ({LEVEL_TITLE}) de la Arquitectura de Workspace IA en mi entorno.\n"
                "Contexto: trabajo con {AGENT}, gestiono {PRIVACY} y mi escenario de servidor es: {SERVER}.\n\n"
                "Pasos obligatorios:\n"
                "1. Lee primero el índice público {LLMS_URL} y descarga el kit limpio desde {KIT_URL}.\n"
                "2. Lee INSTALACIO_IA.md completo y audita mi workspace actual EN MODO LECTURA (sin borrar ni sobrescribir nada).\n"
                "3. Muéstrame un resumen breve con: cuántos proyectos tengo, si algún documento de estado supera las 2.000 palabras, si hay riesgo de filtrar archivos sensibles a Git y el plan exacto para el Nivel {LEVEL_NUM}.\n"
                "4. Espera mi confirmación antes de aplicar ningún cambio y pregúntame solo los datos que no puedas deducir."
            ),
        },
    },
    "pages": {
        "index": {
            "meta_title": "Arquitectura de Workspace IA — Memoria, Coordinador y Backup 3-2-1",
            "meta_desc": "Guía técnica y kit replicable para gobernar decenas de proyectos con agentes de IA de escritorio: memoria acotada, coordinador determinista y sincronización híbrida RGPD.",
            "eyebrow": "INGENIERÍA DE WORKSPACE · v1.0.0 · MIAE 2.1 NIVEL 4",
            "h1": "Arquitectura de Workspace para Agentes de IA",
            "lead": "Cómo pasar de conversaciones aisladas a gobernar más de 50 proyectos entre sobremesa, portátil y nodo doméstico 24/7: memoria compartida con techo de palabras, panel coordinador sin dependencias y copia 3-2-1 blindada para datos sensibles (RGPD).",
            "cta_diag": "Haz el test de encaje (7 preguntas)",
            "cta_demo": "Probar demo del Coordinador",
            "cta_kit": "Descargar Kit (.zip)",
            "metrics": [
                ("51", "Proyectos gobernados en producción", ""),
                ("<= 2.000w", "Techo estricto por PROJECT_STATUS.md", "terra"),
                ("-89%", "Ahorro de contexto en compactación real", "green"),
                ("0 deps", "Python 3 puro · 100% auditable", ""),
            ],
            "svg_caption": "Figura 1. Blueprint de los tres pilares complementarios: Memoria Acotada (3 capas + archivo frío), Coordinador Determinista (scan_projects.py) y Sincronización Híbrida 3-2-1 con cortafuegos RGPD.",
            "intro_h2": "Por qué esta arquitectura y cómo complementa «Memoria expandida»",
            "intro_ps": [
                "El ecosistema de <strong>Memoria expandida</strong> de Juan José de Haro resolvió un problema fundamental: evitar la amnesia de los agentes dentro de un ordenador compartiendo perfil, notas y wiki entre herramientas como Antigravity, Claude Code o Codex.",
                "Cuando el volumen crece hasta decenas de proyectos reales —en mi caso, <strong>51 proyectos activos</strong> entre aplicaciones educativas, juegos de aula, automatización doméstica y utilidades personales trabajando con <strong>Antigravity (AGY CLI)</strong>—, aparecen tres nuevos retos: archivos de estado que se inflan hasta miles de palabras, pérdida de visibilidad global sobre cientos de tareas pendientes y el riesgo crítico de sincronizar equipos sin exponer jamás datos escolares (RGPD) ni claves privadas en GitHub.",
                "Esta guía documenta una arquitectura modular, probada en producción y <strong>agnóstica de herramienta</strong>: puedes aplicarla con <strong>AGY CLI, Claude Code, Codex o Gemini CLI</strong> y adoptar únicamente el nivel que realmente necesites.",
            ],
            "quick_h2": "Empieza con tu agente en 1 clic",
            "quick_intro": "Copia cualquiera de estas indicaciones en tu agente de escritorio. La primera no modifica nada: solo audita tu equipo y valora si te encaja.",
            "tabs": [
                (
                    "tab-audit",
                    "1. Auditar mi sistema",
                    "Prompt de auditoría en modo solo lectura (recomendado para empezar)",
                    "Consulta la arquitectura publicada en https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Audita mi workspace actual EN MODO SOLO LECTURA (sin crear ni modificar ningún archivo):\n"
                    "1) Cuenta cuántos proyectos tengo y qué tamaño (en palabras) tienen mis archivos de estado o instrucciones.\n"
                    "2) Detecta si tengo archivos sensibles (.env, .xlsx, .csv, .db) expuestos sin .gitignore_global.\n"
                    "3) Valora de forma honesta cuál de los 4 niveles modulares me conviene adoptar (Nivel 1, 2, 3 o 4) y qué partes NO necesito.",
                ),
                (
                    "tab-install",
                    "2. Implantar el Kit",
                    "Prompt de implantación modular guiada (v1.0.0)",
                    "Quiero implantar la Arquitectura de Workspace IA adaptada a mi caso.\n"
                    "Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, "
                    "descomprímelo en una carpeta temporal, lee completo INSTALACIO_IA.md y revisa los scripts antes de ejecutar nada.\n"
                    "Pregúntame qué nivel modular quiero implantar y solo los datos que no puedas deducir de mi equipo.",
                ),
                (
                    "tab-update",
                    "3. Comprobar versión",
                    "Prompt de verificación y actualización segura",
                    "Comprueba https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json y compáralo con mi instalación local.\n"
                    "Si hay una versión nueva, lee novetats.md y ACTUALITZACIO_IA.md, resúmeme los cambios y pídeme confirmación antes de actualizar scripts, conservando intactos mi perfil, notas y proyectos.",
                ),
            ],
            "pillars_h2": "Explora cada pieza de la arquitectura",
            "pillars": [
                ("01 · MEMORIA", "Memoria acotada y notas compartidas", "Regla 350 / 400 / 2.000 palabras, rotación lossless a HISTORIC_SESSIONS.md y por qué tener 50 proyectos no multiplica el consumo de contexto.", "memoria.html", ""),
                ("02 · GOBERNANZA", "Coordinador del Workspace (+ Demo)", "Un solo script Python sin dependencias genera JSON, Markdown y Dashboard HTML con semáforo Git, auditoría y prompt CLI en 1 clic.", "coordinador.html", ""),
                ("03 · SEGURIDAD", "Sincronización 3-2-1 y blindaje RGPD", "Doble canal GitHub Privado + rclone, .gitignore_global, opciones de nodo 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) y snapshots Btrfs/ZFS.", "sincronitzacio.html", "terra"),
                ("04 · DECISIÓN", "Autodiagnóstico interactivo y Prompts", "Test de 7 preguntas para decidir una adopción parcial o total + generador de prompt a medida para cualquier agente de escritorio.", "diagnostic.html", "green"),
            ],
        },
        "memoria": {
            "meta_title": "Memoria Acotada y Notas Compartidas · Arquitectura de Workspace IA",
            "meta_desc": "Sistema de 3 capas activas con techo de palabras (350 / 400 / 2.000) y archivo frío bajo demanda para evitar la degradación del contexto.",
            "eyebrow": "PILAR 01 · GESTIÓN DEL CONTEXTO",
            "h1": "Memoria Acotada en 3 Capas y Notas Compartidas",
            "lead": "Tener 50 proyectos no satura la memoria de un agente porque no se leen todos a la vez. El peligro real es un único PROJECT_STATUS.md que crece sin freno sesión tras sesión.",
            "svg_caption": "Figura 2. Evidencia de auditoría real (proyecto de automatización doméstica anonimizado): la rotación lossless pasó de 16.000 palabras (871 líneas) a 1.705 palabras (-89% de contexto al abrir sesión), archivando 14.296 palabras en HISTORIC_SESSIONS.md.",
            "layers_h2": "Anatomía de las 3 capas activas + archivo frío",
            "layers_table_head": ["Capa", "Archivos", "Techo", "Cuándo se lee", "Función principal"],
            "layers_rows": [
                ["Capa 1 · Reglas fijas", "GEMINI.md / CLAUDE.md / AGENTS.md", "~350 palabras", "Siempre (arranque)", "Protocolo de continuidad, normas RGPD y regla del techo."],
                ["Capa 2 · Experiencia compartida", "PROFILE.md + notes/INDEX.md", "<= 400 palabras", "Siempre / transversal", "Entorno operativo, herramientas preferidas y decisiones válidas para todos los proyectos."],
                ["Capa 3 · Estado vivo de proyecto", "PROJECT_STATUS.md", "<= 2.000 palabras", "Solo al entrar al proyecto", "Especificaciones vigentes, última sesión, Checkpoint exacto y tareas [ ]."],
                ["Archivo frío (sin pérdida)", "HISTORIC_SESSIONS.md", "Sin límite", "Solo bajo demanda", "Actas históricas y listas [x] antiguas. 0 tokens al inicio de sesión."],
            ],
            "shared_h2": "Notas compartidas entre proyectos sin duplicaciones",
            "shared_ps": [
                "Una corrección hecha trabajando en un proyecto (por ejemplo: «no propongas botones de VS Code porque trabajo en CLI», o «hay que migrar a OAuth propio para rclone») debe servir para todos los demás proyectos. Esto vive dentro del repositorio central de configuración (<code>workspace-config/</code>) en dos archivos ultracortos: <code>PROFILE.md</code> (~160 palabras) y <code>notes/INDEX.md</code> (~170 palabras).",
                "Cuando un apunte transversal crece más allá de 5–8 líneas, se extrae a un archivo específico dentro de <code>notes/&lt;tema&gt;.md</code> y en <code>INDEX.md</code> solo queda una línea de enlace. Así el conjunto transversal se mantiene siempre en torno a las <strong>300–400 palabras</strong>.",
            ],
            "case_callout_title": "El caso real de las 16.000 palabras (por qué hace falta un techo)",
            "case_callout_body": "Al auditar nuestro propio workspace antes de implantar el techo, la media de los 50 proyectos era saludable (1.042 palabras), pero un proyecto muy activo con 33 sesiones acumuladas había alcanzado las <strong>16.000 palabras (871 líneas)</strong> e incluso contenía tareas duplicadas literalmente. Al aplicar la rotación lossless hacia <code>HISTORIC_SESSIONS.md</code>, el archivo vivo bajó a <strong>1.705 palabras</strong> conservando el 100% del histórico consultable.",
            "compare_h2": "Rotación determinista frente al «Agente del sueño» (dreaming nocturno)",
            "compare_ps": [
                "El modelo de <em>Memoria expandida</em> propone un repaso diario con IA que relee conversaciones y consolida las capas. Es una idea excelente cuando se combinan muchas conversaciones informales.",
                "En nuestra arquitectura orientamos el mantenimiento de forma <strong>determinista y a coste cero de tokens</strong>: el agente actualiza <code>PROJECT_STATUS.md</code> al cierre de sesión y <code>scan_projects.py</code> vigila automáticamente si algún proyecto supera las 2.000 palabras, destacándolo en la pestaña <code>Auditoría</code> y añadiendo la instrucción de compactación al botón de prompt CLI. Todo queda bajo supervisión humana directa.",
            ],
        },
        "coordinador": {
            "meta_title": "Coordinador del Workspace · Arquitectura de Workspace IA",
            "meta_desc": "Taxonomía plana por prefijos, script Python sin dependencias y panel HTML/MD/JSON con semáforo Git, auditoría de salud y demo interactiva.",
            "eyebrow": "PILAR 02 · GOBERNANZA VISUAL Y PARA AGENTES",
            "h1": "El Coordinador del Workspace (scan_projects.py)",
            "lead": "Cuando gestionas decenas de carpetas, el problema ya no es programar, sino saber qué hay a medias, qué tiene cambios sin subir a Git y qué proyecto necesita mantenimiento documental.",
            "demo_cta_title": "Prueba el Coordinador ahora mismo (sin instalar nada)",
            "demo_cta_desc": "Hemos preparado una demo interactiva completa con 10 proyectos ficticios (incluido un proyecto que supera las 2.000 palabras, uno con cambios Git locales y uno de domótica solo-local).",
            "demo_cta_btn": "Abrir Demo Interactiva del Coordinador →",
            "svg_caption": "Figura 3. Pipeline de scan_projects.py: escanea la taxonomía plana + extra-projects.json y genera tres salidas sincronizadas para humanos y agentes.",
            "tax_h2": "Taxonomía plana por prefijos (por qué no subcarpetas profundas)",
            "tax_ps": [
                "En lugar de crear árboles anidados (<code>Proyectos/Educacion/CicloSuperior/Mates/...</code>) que alargan las rutas en Windows y dificultan los scripts, todos los proyectos viven en un solo nivel con prefijos visuales estándar: <code>EDU -</code>, <code>JOC -</code>, <code>NAS -</code> y <code>PERS -</code>.",
                "Esto garantiza un orden alfabético natural en el Explorador de archivos, rutas cortas para el terminal CLI y categorización automática instantánea dentro del Coordinador.",
            ],
            "features_h2": "Qué aporta cada salida generada",
            "features": [
                ("WORKSPACE_INDEX.json", "Base de datos estructurada", "Contiene todos los proyectos, contadores de palabras, estado Git, commits de los últimos 14 días, tareas pendientes y avisos de salud para cualquier automatización o agente.", ""),
                ("WORKSPACE_DASHBOARD.md", "Mapa global de < 2.000 palabras para la IA", "Permite que el agente responda preguntas transversales («¿qué tarea prioritaria tengo en EDU?») leyendo un único archivo corto en lugar de abrir 50 carpetas.", "green"),
                ("WORKSPACE_DASHBOARD.html", "Panel interactivo autocontenido (PWA)", "4 pestañas (Proyectos, Tareas pendientes con detección PRIORITARIO, Actividad 14d y Auditoría), barra de progreso, filtro de cambios Git y modo móvil listo para consultar vía VPN.", ""),
                ("extra-projects.json", "Proyectos locales fuera de Git", "Permite indexar carpetas sensibles o locales (ej. domótica) dentro del mismo panel con la etiqueta LOCAL, sin forzarlas a subir a GitHub ni generar falsos avisos de auditoría.", "terra"),
            ],
            "cli_h2": "Diseñado para flujos CLI (sin depender de ningún IDE)",
            "cli_ps": [
                "Cada modal de proyecto incluye tres acciones prácticas para usuarios de terminal (AGY CLI, Claude Code, Codex, Gemini CLI): <strong>Copiar comando cd</strong>, <strong>Copiar ruta</strong> y <strong>Copiar prompt CLI</strong>.",
                "El botón de prompt genera automáticamente un encargo contextual con el nombre del proyecto, el Checkpoint vigente, la primera tarea pendiente, los avisos de auditoría y —si supera las 2.000 palabras— la instrucción exacta para compactar el histórico hacia <code>HISTORIC_SESSIONS.md</code>.",
            ],
        },
        "sincronitzacio": {
            "meta_title": "Sincronización Multiequipo, Backup 3-2-1 y RGPD · Arquitectura de Workspace IA",
            "meta_desc": "Doble canal Git + rclone, blindaje .gitignore_global contra filtraciones RGPD y opciones de hardware 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi).",
            "eyebrow": "PILAR 03 · CONTINUIDAD MULTIEQUIPO Y PRIVACIDAD",
            "h1": "Sincronización Híbrida, Backup 3-2-1 y Blindaje RGPD",
            "lead": "Sincronizar carpetas de código con clientes genéricos de nube (Dropbox, Drive Desktop, Synology Drive) acaba corrompiendo repositorios Git. Y subir hojas de alumnado o .env a GitHub es inaceptable. La solución es separar físicamente ambos canales.",
            "svg_caption": "Figura 4. Doble canal protegido en origen por .gitignore_global: el código y la memoria viajan por Git; los secretos y los datos RGPD viajan exclusivamente por rclone, respaldados por un nodo 24/7 con snapshots.",
            "rule321_h2": "Cómo se cumple la regla 3-2-1",
            "rule321_cards": [
                ("3+ COPIAS", "Sobremesa, Portátil, Nodo 24/7 y Nube", "Ningún equipo individual es un punto único de fallo. Un portátil perdido o averiado se recupera clonando el mapa de repositorios y descargando el canal privado.", ""),
                ("2 SOPORTES", "Local (NVMe/RAID Btrfs) + Externo", "Discos locales de los ordenadores y RAID del servidor doméstico combinados con almacenamiento externo versionado (GitHub Privado + Nube rclone).", "green"),
                ("1 FUERA DE CASA", "Copia offsite versionada", "Git conserva todo el historial de código y memoria fuera del domicilio; rclone replica los secretos y archivos sensibles en la nube privada elegida.", "terra"),
            ],
            "hw_h2": "Opciones de hardware para el Nodo 24/7 (no hace falta un NAS caro)",
            "hw_intro": "En mi entorno en producción utilizo un <strong>NAS doméstico Synology</strong> con Docker y snapshots Btrfs, pero el script <code>sync-nas.sh</code> solo necesita Linux, Git, rclone, jq y Python 3. Puedes replicarlo con cualquiera de estas opciones:",
            "hw_head": ["Opción de hardware", "Consumo / Coste orientativo", "Puntos fuertes", "Cuándo elegirla"],
            "hw_rows": [
                ["NAS doméstico (Synology, QNAP, UGREEN, TrueNAS)", "~15–25 W · Coste medio-alto", "RAID redundante, snapshots Btrfs/ZFS nativos, Docker integrado y gestión visual.", "Si ya tienes un NAS en casa o quieres almacenamiento familiar centralizado (caso real del autor)."],
                ["Mini-PC bajo consumo (Intel N100 / NUC + Linux o Proxmox)", "~6–12 W · ~150–250 €", "Muy potente para Docker, servicios locales y ZFS/Btrfs, silencioso y ampliable.", "Mejor relación potencia/precio si montas un servidor doméstico desde cero."],
                ["Raspberry Pi 4 / 5 con SSD USB o NVMe", "~3–6 W · ~80–130 €", "Consumo mínimo 24/7, suficiente de sobra para Git + rclone + Coordinador cada 15 min.", "Opción más económica y compacta para tener copia desatendida continua."],
                ["Sin servidor 24/7 (solo PC + Portátil)", "0 € extra", "Cero mantenimiento de servidor: el script en 1 clic sincroniza al cambiar de equipo.", "Ideal en el Nivel 3 si ya tienes suficiente seguridad con PC + Portátil + GitHub + Nube."],
            ],
            "pitfalls_h2": "4 lecciones reales aprendidas en producción",
            "pitfalls": [
                ("Nunca clientes de carpeta sobre .git", "Synology Drive, OneDrive o Google Drive Desktop generan conflictos de bloqueo (.git/index.lock) y duplican miles de archivos de node_modules. La ejecución manual en 1 clic en los ordenadores Windows + ciclo cada 15 min en el nodo 24/7 evita bloqueos mientras trabajas."),
                ("Preservar nombres reales con tildes y espacios (projects-map.json)", "Los slugs de GitHub no admiten tildes ni espacios. Un archivo JSON central mapea cada URL de repositorio hacia el nombre real de carpeta en todos los equipos, conciliando automáticamente los cambios de nombre."),
                ("Evitar el «efecto bumerán» al borrar proyectos", "Si borras una carpeta local sin quitarla de projects-map.json, la siguiente sincronización volverá a clonarla automáticamente desde GitHub. Hay que desvincularla primero del mapa."),
                ("Aviso crítico 2026: Client ID OAuth propio en rclone", "El client_id compartido de Google Drive en rclone se retira en 2026. Conviene crear una app OAuth propia (gratuita) en Google Cloud Console en modo Producción, o bien usar Nextcloud/WebDAV/S3 privado como destino de rclone."),
            ],
        },
        "diagnostic": {
            "meta_title": "Autodiagnóstico Interactivo y Prompts · Arquitectura de Workspace IA",
            "meta_desc": "Test de 7 preguntas para valorar la adopción parcial o total y catálogo de prompts copiables para auditar e implantar la arquitectura con cualquier agente.",
            "eyebrow": "EVALUACIÓN MODULAR · PROMPTS LISTOS PARA COPIAR",
            "h1": "Autodiagnóstico Interactivo y Catálogo de Prompts",
            "lead": "No todo el mundo necesita un NAS ni 50 repositorios. Responde 7 preguntas rápidas para obtener una valoración honesta de qué te encaja —y qué te ahorras—, o utiliza directamente los prompts de auditoría con tu agente.",
            "prompts_h2": "Catálogo de 4 prompts estándar para tu agente de escritorio",
            "prompts_intro": "Todos los prompts están redactados para funcionar indistintamente con <strong>AGY CLI, Claude Code, Codex, Gemini CLI</strong> o editores con agente integrado.",
            "prompts": [
                (
                    "p-audit",
                    "Prompt 1 · Auditoría diagnóstica de tu equipo (Solo lectura)",
                    "Audita mi workspace actual EN MODO SOLO LECTURA (no crees ni modifiques ningún archivo) tomando como referencia https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.\n"
                    "Analiza y preséntame una tabla breve con:\n"
                    "1. Número de carpetas de proyecto y cuáles tienen documento de estado o README.\n"
                    "2. Recuento de palabras de mis archivos de instrucciones globales y de estado de proyecto (marca los que superen las 2.000 palabras).\n"
                    "3. Riesgos de privacidad: detecta si existen archivos .env, .xlsx, .csv o .db dentro de carpetas con .git y comprueba si tengo core.excludesfile configurado.\n"
                    "4. Recomendación honesta de qué Nivel (1, 2, 3 o 4) de Arquitectura de Workspace IA me aporta más valor ahora mismo.",
                ),
                (
                    "p-compact",
                    "Prompt 2 · Compactación lossless de un PROJECT_STATUS.md inflado (> 2.000 palabras)",
                    "Audita el archivo PROJECT_STATUS.md de este proyecto y cuenta cuántas palabras tiene.\n"
                    "Si supera las 2.000 palabras, aplica una rotación LOSSLESS (cero pérdida de información):\n"
                    "1. Mueve todas las actas de sesiones anteriores (excepto la última) y listas antiguas de tareas completadas [x] a HISTORIC_SESSIONS.md (o docs/HISTORIC_SESSIONS.md).\n"
                    "2. Deja en PROJECT_STATUS.md solo: Especificaciones vigentes, Estado general, Última sesión, Punto exacto donde nos quedamos, enlace a HISTORIC_SESSIONS.md y Tareas pendientes [ ] (eliminando duplicados literales si los hay).\n"
                    "3. Verifica con recuento de palabras que PROJECT_STATUS.md queda por debajo de 2.000 palabras antes de cerrar.",
                ),
                (
                    "p-rgpd",
                    "Prompt 3 · Auditoría de blindaje RGPD y secretos antes de sincronizar",
                    "Haz una auditoría de seguridad sobre este workspace antes de configurar ninguna sincronización Git:\n"
                    "1. Comprueba si git config --global core.excludesfile apunta a un .gitignore_global válido.\n"
                    "2. Compara sus reglas con https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.\n"
                    "3. Busca en todos los repositorios locales si hay algún archivo .env, .xlsx, .csv, .db, .sqlite o mcp_config.json rastreado por Git (`git ls-files`).\n"
                    "4. Si encuentras riesgos, propón el plan de remediación paso a paso sin subir ni borrar nada automáticamente.",
                ),
                (
                    "p-deploy",
                    "Prompt 4 · Implantar el Coordinador (scan_projects.py) en mi workspace",
                    "Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, revisa el código fuente delante de mí para confirmar que no tiene dependencias externas ni rutas extrañas, guárdalo en mi carpeta de scripts del workspace y ejecútalo en local para generar WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md y WORKSPACE_DASHBOARD.html.\n"
                    "Al terminar, resúmeme los avisos detectados en la pestaña Auditoría.",
                ),
            ],
        },
        "maduresa": {
            "meta_title": "Evolución, Estado de Madurez y MIAE 2.1 · Arquitectura de Workspace IA",
            "meta_desc": "Relato didáctico de la evolución real, matriz honesta de madurez por componente y declaración transparente según el marco MIAE 2.1.",
            "eyebrow": "TRANSPARENCIA TÉCNICA Y PEDAGÓGICA",
            "h1": "Proceso Evolutivo, Madurez Actual y Marco MIAE 2.1",
            "lead": "Una arquitectura solo es útil si explica también qué ha fallado por el camino, qué está consolidado en el día a día y qué sigue en fase de exploración.",
            "journey_h2": "Cómo ha evolucionado el sistema (de 2 capas a la arquitectura actual)",
            "journey_steps": [
                ("Fase 1 · Continuidad básica", "Un archivo PROJECT_STATUS.md por proyecto y reglas globales en GEMINI.md. Resuelve la pérdida de contexto dentro de cada proyecto, pero sin índice global ni techo de tamaño."),
                ("Fase 2 · Sincronización multiequipo 3-2-1", "Al alternar entre sobremesa y portátil docente, se descartan clientes genéricos sobre .git y se adopta el doble canal (GitHub Privado + rclone RGPD) con un nodo doméstico 24/7 en Docker."),
                ("Fase 3 · Gobernanza visual (Coordinador)", "Con 50 proyectos ya no bastan las carpetas: nace scan_projects.py para indexar estado, salud Git, actividad de 14 días, tareas prioritarias y prompts CLI en un HTML estático."),
                ("Fase 4 · Memoria acotada (300 / 2.000 palabras)", "Contrastando el sistema con Memoria expandida de Juanjo de Haro y midiendo el workspace real (¡16.000 palabras en un solo proyecto!), se incorpora PROFILE.md + notes/INDEX.md, techo automático en la Auditoría y rotación lossless."),
            ],
            "matrix_h2": "Estado de madurez actual por componente",
            "matrix_head": ["Componente", "Estado", "Evidencia real", "Notas / Limitaciones"],
            "matrix_rows": [
                ["Taxonomía plana + PROJECT_STATUS.md con techo", "prod", "51/51 proyectos indexados, techo auditado automáticamente", "Requiere disciplina de archivar en HISTORIC_SESSIONS.md al cierre."],
                ["Perfil y Notas compartidas (<= 400w)", "prod", "327 palabras conjuntas sincronizadas por Git", "Conviene mover apuntes largos a notes/<tema>.md para no superar 400w."],
                ["Coordinador del Workspace (scan_projects.py)", "prod", "HTML + MD + JSON en ~10 s para 51 repos, 0 dependencias", "Estático (solo lectura); las ediciones se delegan al agente CLI."],
                ["Doble canal GitHub Privado + rclone RGPD", "wip", "Sincronización diaria estable en PC, portátil y NAS", "Conviene migrar a Client ID OAuth propio de Google Cloud durante 2026."],
                ["Nodo 24/7 Docker + Snapshots Btrfs", "prod", "Ciclos cada 15 minutos operativos", "Aplicable igualmente a Mini-PC Linux o Raspberry Pi."],
                ["Visor móvil del Coordinador vía VPN (Tailscale)", "next", "HTML ya adaptado como PWA móvil", "Pendiente contenedor nginx solo-lectura expuesto únicamente en red privada."],
                ["Buscador local de conversaciones (transcript.jsonl)", "next", "Fase de diseño", "Permitirá buscar decisiones antiguas sin cargar conversaciones en el contexto."],
            ],
            "status_labels": {
                "prod": "🟢 Producción consolidada",
                "wip": "🟡 En transición operativa",
                "next": "🔵 Hoja de ruta",
            },
            "miae_h2": "Declaración de uso de IA según el marco MIAE 2.1",
            "miae_intro": "Siguiendo el <strong>Marco para la integración de la IA generativa (MIAE 2.1)</strong> de Juan José de Haro, declaramos el reparto real del trabajo por componentes y no solo una etiqueta genérica:",
            "miae_rows": [
                ("Nivel 4 · Cocreación (Global)", "La arquitectura nace de la experiencia real de David Cordones operando +50 proyectos, auditada, contrastada y refinada mediante diálogo bidireccional iterativo con el agente (AGY CLI). El autor toma todas las decisiones técnicas, de privacidad, de alcance y de validación."),
                ("Nivel 4–5 · Supervisión técnica en generación", "La redacción del generador estático, los diagramas vectoriales SVG y la adaptación a los 5 idiomas se han elaborado con asistencia avanzada de IA bajo especificación, revisión, auditoría de privacidad y validación humana final."),
            ],
            "miae_link_label": "Consultar el marco oficial MIAE 2.1 →",
        },
        "novetats": {
            "meta_title": "Novedades y Registro de Versiones · Arquitectura de Workspace IA",
            "meta_desc": "Historial de versiones (v1.0.0), control automático mediante VERSION.json y procedimiento de actualización segura para agentes.",
            "eyebrow": "CONTROL DE VERSIONES · SEMVER",
            "h1": "Registro de Novedades y Versiones",
            "lead": "Esta guía y su kit utilizan versionado semántico (MAJOR.MINOR.PATCH) publicado en VERSION.json para que tu agente pueda comprobar en un segundo si hay mejoras disponibles.",
            "check_prompt_title": "Prompt rápido para comprobar si tienes la última versión",
            "check_prompt_body": "Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json y https://elcordones.github.io/arquitectura-workspace-ia/es/novetats.md. Dime cuál es la última versión publicada, qué aporta respecto a mi configuración actual y si merece la pena actualizar mi script scan_projects.py o mis plantillas.",
            "releases": [
                {
                    "ver": "v1.0.0",
                    "date": "2026-12-07",
                    "title": "Publicación inicial multilingüe y Kit Replicable",
                    "items": [
                        "Publicación completa en 5 idiomas (Catalán, Castellano, Gallego, Euskera e Inglés) con versión Markdown paralela para agentes (LLMS.md y .md por página).",
                        "Especificación de la memoria acotada en 3 capas (350 / 400 / 2.000 palabras) + archivo frío lossless HISTORIC_SESSIONS.md.",
                        "Publicación de scan_projects.py sanitizado (0 dependencias) con semáforo Git, actividad 14 días, auditoría del límite de 2.000 palabras, extra-projects.json y botón de prompt CLI.",
                        "Demo interactiva en vivo del Coordinador con 10 proyectos ficticios y Cuestionario de Autodiagnóstico de 7 preguntas con generador de prompt a medida.",
                        "Documentación multihardware para el nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o modo sin servidor) y declaración transparente MIAE 2.1 Nivel 4.",
                    ],
                }
            ],
        },
    },
}
