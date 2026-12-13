# Arquitectura de Workspace para Agentes de IA

> Cómo pasar de conversaciones aisladas a gobernar más de 50 proyectos entre sobremesa, portátil y nodo doméstico 24/7: memoria compartida con techo de palabras, panel coordinador sin dependencias y copia 3-2-1 blindada para datos sensibles (RGPD).

## Por qué esta arquitectura y cómo complementa «Memoria expandida»

El ecosistema de Memoria expandida de Juan José de Haro resolvió un problema fundamental: evitar la amnesia de los agentes dentro de un ordenador compartiendo perfil, notas y wiki entre herramientas como Antigravity, Claude Code o Codex.

Cuando el volumen crece hasta decenas de proyectos reales —en mi caso, +50 proyectos activos entre aplicaciones educativas, juegos de aula, automatización doméstica y utilidades personales trabajando con Antigravity (AGY CLI)—, aparecen tres nuevos retos: archivos de estado que se inflan hasta miles de palabras, pérdida de visibilidad global sobre cientos de tareas pendientes y el riesgo crítico de sincronizar equipos sin exponer jamás datos escolares (RGPD) ni claves privadas en GitHub.

Esta guía documenta una arquitectura modular, probada en producción, contrastada con las comunidades docentes de Telegram ChatGPT-IA-edu y Vibe Coding Educativo, y agnóstica de herramienta: puedes aplicarla con AGY CLI, Claude Code, Codex o Gemini CLI y adoptar únicamente el nivel que realmente necesites.

> **Si no tienes perfil técnico, empieza por el Nivel 1 (sin scripts ni servidor)** No hace falta montar ningún NAS, ni instalar rclone, ni tocar scripts para sacarle partido. Si solo quieres que tu agente no pierda el hilo de un curso o de unas cuantas aplicaciones de aula, empieza por el Nivel 1 (solo 4 archivos cortos de texto Markdown en 3 capas). Puedes comprobar qué nivel te conviene en 1 minuto con el test de autodiagnóstico de 7 preguntas.

## Empieza con tu agente en 1 clic

### 1. Auditar mi sistema — Prompt de auditoría en modo solo lectura (recomendado para empezar)

```text
Consulta la arquitectura publicada en https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Audita mi workspace actual EN MODO SOLO LECTURA (sin crear ni modificar ningún archivo):
1) Cuenta cuántos proyectos tengo y qué tamaño (en palabras) tienen mis archivos de estado o instrucciones.
2) Detecta si tengo archivos sensibles (.env, .xlsx, .csv, .db) expuestos sin .gitignore_global.
3) Valora de forma honesta cuál de los 4 niveles modulares me conviene adoptar (Nivel 1, 2, 3 o 4) y qué partes NO necesito.
```

### 2. Implantar el Kit — Prompt de implantación modular guiada (v1.4.0)

```text
Quiero implantar la Arquitectura de Workspace IA adaptada a mi caso.
Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, descomprímelo en una carpeta temporal, lee completo INSTALACIO_IA.md y revisa los scripts antes de ejecutar nada.
Pregúntame qué nivel modular quiero implantar y solo los datos que no puedas deducir de mi equipo.
```

### 3. Comprobar versión — Prompt de verificación y actualización segura

```text
Comprueba https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json y compáralo con mi instalación local (ejecuta scan_projects.py --version o revisa kit_version en WORKSPACE_INDEX.json).
Si hay una versión nueva, lee novetats.md y ACTUALITZACIO_IA.md, resúmeme los cambios y pídeme confirmación antes de actualizar scripts, conservando intactos mi perfil, notas y proyectos.
```

## Explora cada pieza de la arquitectura

- **01 · MEMORIA · [Memoria acotada y notas compartidas](memoria.md)**: Regla 350 / 400 / 2.000 palabras, rotación lossless a HISTORIC_SESSIONS.md y por qué tener 50 proyectos no multiplica el consumo de contexto.
- **02 · GOBERNANZA · [Coordinador del Workspace (+ Demo)](coordinador.md)**: Un solo script Python sin dependencias genera JSON, Markdown y Dashboard HTML con semáforo Git, auditoría y prompt CLI en 1 clic.
- **03 · SEGURIDAD · [Sincronización 3-2-1 y blindaje RGPD](sincronitzacio.md)**: Doble canal GitHub Privado + rclone, .gitignore_global, opciones de nodo 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) y snapshots Btrfs/ZFS.
- **04 · DECISIÓN · [Autodiagnóstico interactivo y Prompts](diagnostic.md)**: Test de 7 preguntas para decidir una adopción parcial o total + generador de prompt a medida para cualquier agente de escritorio.

## Glosario multinivel del corpus (33 términos)

A lo largo de toda la guía, los términos técnicos aparecen marcados con un subrayado punteado discreto: pasa el ratón o tócalos para leer una definición sencilla sin perder el hilo, o explora el glosario completo filtrable por nivel de lectura.

- [Explorar el Glosario completo (33 términos por niveles) →](glossari.md)
