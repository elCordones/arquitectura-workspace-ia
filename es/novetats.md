# Registro de Novedades y Versiones

> Esta guía y su kit utilizan versionado semántico (MAJOR.MINOR.PATCH) publicado en VERSION.json para que tu agente pueda comprobar en un segundo si hay mejoras disponibles.

### Prompt rápido para comprobar si tienes la última versión

```text
Consulta https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json y https://elcordones.github.io/arquitectura-workspace-ia/es/novetats.md. Dime cuál es la última versión publicada, qué aporta respecto a mi configuración actual y si merece la pena actualizar mi script scan_projects.py o mis plantillas.
```

## v1.0.0 (2026-12-07) — Publicación inicial multilingüe y Kit Replicable

- Publicación completa en 5 idiomas (Catalán, Castellano, Gallego, Euskera e Inglés) con versión Markdown paralela para agentes (LLMS.md y .md por página).
- Especificación de la memoria acotada en 3 capas (350 / 400 / 2.000 palabras) + archivo frío lossless HISTORIC_SESSIONS.md.
- Publicación de scan_projects.py sanitizado (0 dependencias) con semáforo Git, actividad 14 días, auditoría del límite de 2.000 palabras, extra-projects.json y botón de prompt CLI.
- Demo interactiva en vivo del Coordinador con 10 proyectos ficticios y Cuestionario de Autodiagnóstico de 7 preguntas con generador de prompt a medida.
- Documentación multihardware para el nodo 24/7 (NAS Synology/QNAP/TrueNAS, Mini-PC Linux, Raspberry Pi o modo sin servidor) y declaración transparente MIAE 2.1 Nivel 4.

