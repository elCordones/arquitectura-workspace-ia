# Registro de Novedades y Versiones

> Esta guía y su kit utilizan versionado semántico (MAJOR.MINOR.PATCH) publicado en VERSION.json para que tu agente pueda comprobar en un segundo si hay mejoras disponibles.

### Prompt rápido para comprobar si tienes la última versión

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json y https://elcordones.github.io/arquitectura-workspace-ia/es/novetats.md. Dime cuál es la última versión publicada, qué aporta respecto a mi configuración actual y si merece la pena actualizar mi script scan_projects.py o mis plantillas.
```

## v1.4.0 (2026-12-13) — Endurecimiento de seguridad (revisión técnica), Coordinador multilingüe y cifrado rclone crypt

- Endurecimiento de los scripts de sincronización (sync-windows.ps1 y sync-nas.sh): verificación obligatoria de core.excludesfile antes de cualquier commit, bloqueo de secretos en staging, clonación automática desde projects-map.json y subida de workspace-config en Windows.
- Canal privado blindado: recomendación y guía de cifrado cliente con rclone crypt (cloud_crypt:), modo -Mode purge para borrados definitivos RGPD sin efecto bumerán, aclaración de copy --update vs bisync y patrones afinados y simétricos entre gitignore_global.txt y rclone-filter.txt.
- Coordinador scan_projects.py v1.4.0 (--version y kit_version en JSON): parser multilingüe para los 5 idiomas, eliminación de falsos avisos en el Nivel 2 sin projects-map.json, indicador de error/timeout de Git (⚠️ Git?), aviso de commits posteriores a la última sesión documentada, enlaces Markdown codificados (%20) y techo adaptativo garantizado < 2.000 palabras en WORKSPACE_DASHBOARD.md.
- Coherencia documental y maquetación: corrección CSS del salto de línea en .callout > strong, versiones unificadas en el kit y en el blueprint SVG, precisión de 4 archivos en 3 capas en el Nivel 1, matiz justo sobre Memoria expandida y enlace directo a la documentación de memoria de Anthropic (a partir de la revisión técnica de Juan José de Haro).

## v1.3.0 (2026-12-12) — Patrón _privada/PROJECT_STATUS.md, guía VPN móvil y buscador de transcripciones

- Soporte para repositorios públicos (GitHub Pages) con _privada/PROJECT_STATUS.md: actualizados kit/scan_projects.py, kit/gitignore_global.txt, kit/rclone-filter.txt, kit/NOTES_INDEX_TEMPLATE.md y la 5.ª lección en producción en los 5 idiomas.
- Guía de exposición móvil del Coordinador vía VPN privada con contenedor nginx solo-lectura (:ro) y tailscale serve (sin exposición pública).
- Nuevo script opcional kit/search_transcripts.py (Python 3 puro, 0 dependencias) para buscar decisiones antiguas en transcript.jsonl y transcript_full.jsonl sin cargar conversaciones en el contexto.

## v1.2.0 (2026-12-08) — Glosario multinivel (33 términos) y definiciones contextuales in-situ

- Nueva subpágina dedicada «Glosario» (glossari.html + glossari.md) en los 5 idiomas con 33 términos del corpus explicados en dos capas: definición sencilla en 1 frase y detalle técnico/aplicación en la arquitectura.
- Buscador instantáneo insensible a tildes y filtros interactivos por nivel de lector (Básico, Intermedio, Avanzado) y área temática (IA y Contexto, Memoria, Git/RGPD, Hardware 24/7).
- Enlazado automático híbrido en la primera aparición de cada término por página: subrayado punteado sutil con popover de previsualización in-situ (escritorio, teclado y táctil móvil) y salto directo con resaltado a glossari.html#termino.
- Validación automática de anclas internas (#fragmento) y paridad de IDs canónicos entre idiomas en build_site.py.
- Nuevo menú superior agrupado en 5 elementos con desplegables descriptivos, selector de idioma compacto (🌐), menú móvil en panel vertical (<dialog>) y navegación secuencial «← Anterior / Siguiente →» al pie de cada capítulo.

## v1.1.0 (2026-12-07) — Créditos y transparencia MIAE 2.1, fuentes locales RGPD, vista previa Telegram y glosario

- Nueva página «Créditos y transparencia» (credits.html) con declaración MIAE 2.1 desglosada por componentes (Nivel 4 para arquitectura/código y Nivel 5 para traducciones), citación APA, licencias y política de privacidad cero-rastreo, aligerando el pie de página.
- Referencia y enlaces explícitos a las comunidades docentes de Telegram ChatGPT-IA-edu (t.me/ChatGPTedu) y Vibe Coding Educativo (t.me/vceduca).
- Alojamiento local de las tipografías Plus Jakarta Sans y JetBrains Mono (WOFF2) y de la insignia CC BY-SA: cero peticiones a Google Fonts ni a CDNs externos.
- Tarjetas Open Graph (1200×630 PNG) localizadas en los 5 idiomas para previsualización limpia en Telegram, arranque sin parpadeo del tema oscuro, navegación por teclado ARIA en las pestañas y página 404 multilingüe.
- Itinerario de entrada para perfiles no técnicos (Nivel 1), glosario desplegable de 8 términos y corrección de coherencia en cifras y terminología (350/400/2.000w, +50 proyectos, precisión de la métrica -89% y panel responsivo).

## v1.0.0 (2026-12-07) — Publicación inicial multilingüe y Kit Replicable

- Publicación completa en 5 idiomas (Catalán, Castellano, Gallego, Euskera e Inglés) con versión Markdown paralela para agentes (LLMS.md y .md por página).
- Especificación de la memoria acotada en 3 capas (350 / 400 / 2.000 palabras) + archivo frío lossless HISTORIC_SESSIONS.md.
- Publicación de scan_projects.py sanitizado (0 dependencias) con semáforo Git, actividad 14 días, auditoría del límite de 2.000 palabras, extra-projects.json y botón de prompt CLI.
- Demo interactiva en vivo del Coordinador con 10 proyectos ficticios y Cuestionario de Autodiagnóstico de 7 preguntas con generador de prompt a medida.
- Documentación multihardware para el nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o modo sin servidor) y declaración transparente MIAE 2.1.

