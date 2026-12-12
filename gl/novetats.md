# Rexistro de Novidades e Versións

> Esta guía e o seu kit utilizan versionado semántico (MAJOR.MINOR.PATCH) publicado en VERSION.json para que o teu axente poida comprobar nun segundo se hai melloras dispoñibles.

### Prompt rápido para comprobar se tes a última versión

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json e https://elcordones.github.io/arquitectura-workspace-ia/gl/novetats.md. Dime cal é a última versión publicada, que achega respecto da miña configuración actual e se paga a pena actualizar o meu script scan_projects.py ou os meus modelos.
```

## v1.3.0 (2026-12-12) — Patrón _privada/PROJECT_STATUS.md, guía VPN móbil e buscador de transcricións

- Soporte para repositorios públicos (GitHub Pages) con _privada/PROJECT_STATUS.md: actualizados kit/scan_projects.py, kit/gitignore_global.txt, kit/rclone-filter.txt, kit/NOTES_INDEX_TEMPLATE.md e a 5.ª lección en produción nos 5 idiomas.
- Guía de exposición móbil do Coordinador vía VPN privada con contedor nginx só-lectura (:ro) e tailscale serve (sen exposición pública).
- Novo script opcional kit/search_transcripts.py (Python 3 puro, 0 dependencias) para buscar decisións antigas en transcript.jsonl e transcript_full.jsonl sen cargar conversas no contexto.

## v1.2.0 (2026-12-08) — Glosario multinivel (33 termos) e definicións contextuais in-situ

- Nova subpáxina dedicada «Glosario» (glossari.html + glossari.md) nos 5 idiomas con 33 termos do corpus explicados en dúas capas: definición sinxela nunha frase e detalle técnico/aplicación na arquitectura.
- Buscador instantáneo insensible a acentos e filtros interactivos por nivel de lector (Básico, Intermedio, Avanzado) e área temática (IA e Contexto, Memoria, Git/RGPD, Hardware 24/7).
- Enlazado automático híbrido na primeira aparición de cada termo por páxina: subliñado punteado sutil con popover de previsualización in-situ (escritorio, teclado e táctil móbil) e salto directo con resaltado a glossari.html#termo.
- Validación automática de áncoras internas (#fragmento) e paridade de IDs canónicos entre idiomas en build_site.py.
- Novo menú superior agrupado en 5 elementos con despregables descritivos, selector de idioma compacto (🌐), menú móbil en panel vertical (<dialog>) e navegación secuencial «← Anterior / Seguinte →» ao pé de cada capítulo.

## v1.1.0 (2026-12-07) — Créditos e transparencia MIAE 2.1, fontes locais RGPD, vista previa Telegram e glosario

- Nova páxina «Créditos e transparencia» (credits.html) con declaración MIAE 2.1 desagregada por compoñentes (Nivel 4 para arquitectura/código e Nivel 5 para traducións), citación APA, licenzas e política de privacidade cero-rastrexo, alixeirando o pé de páxina.
- Referencia e ligazóns explícitas ás comunidades docentes de Telegram ChatGPT-IA-edu (t.me/ChatGPTedu) e Vibe Coding Educativo (t.me/vceduca).
- Aloxamento local das tipografías Plus Jakarta Sans e JetBrains Mono (WOFF2) e da insignia CC BY-SA: cero peticións a Google Fonts nin a CDNs externos.
- Tarxetas Open Graph (1200×630 PNG) localizadas nos 5 idiomas para previsualización limpa en Telegram, arrinque sen escintileo do tema escuro, navegación por teclado ARIA nas lapelas e páxina 404 multilingüe.
- Itinerario de entrada para perfís non técnicos (Nivel 1), glosario despregable de 8 termos e corrección de coherencia en cifras e terminoloxía (350/400/2.000w, +50 proxectos, precisión da métrica -89% e panel responsivo).

## v1.0.0 (2026-12-07) — Publicación inicial multilingüe e Kit Replicable

- Publicación completa en 5 idiomas (Catalán, Castelán, Galego, Éuscaro e Inglés) con versión Markdown paralela para axentes (LLMS.md e .md por páxina).
- Especificación da memoria acoutada en 3 capas (350 / 400 / 2.000 palabras) + arquivo frío lossless HISTORIC_SESSIONS.md.
- Publicación de scan_projects.py saneado (0 dependencias) con semáforo Git, actividade 14 días, auditoría do límite de 2.000 palabras, extra-projects.json e botón de prompt CLI.
- Demo interactiva en vivo do Coordinador con 10 proxectos ficticios e Cuestionario de Autodiagnose de 7 preguntas con xerador de prompt á medida.
- Documentación multihardware para o nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi ou modo sen servidor) e declaración transparente MIAE 2.1.

