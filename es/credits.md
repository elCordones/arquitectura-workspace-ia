# Créditos, Transparencia de Uso de IA y Privacidad

> Cómo se ha elaborado esta guía, qué papel ha tenido la IA en cada componente, con qué comunidades docentes se ha contrastado y por qué esta web no envía ningún dato tuyo a terceros.

## Autoría

Arquitectura de Workspace IA es obra de David Cordones (2026), fruto de la experiencia real operando más de 50 proyectos educativos, juegos de aula, utilidades personales y automatización doméstica con agentes de IA de escritorio.

Todo el código fuente del generador, las plantillas y el kit replicable son públicos y auditables en el repositorio github.com/elCordones/arquitectura-workspace-ia.

## Declaración de uso de IA por componentes (Marco MIAE 2.1)

Siguiendo el Marco para la integración de la IA generativa (MIAE 2.1) de Juan José de Haro, declaramos el nivel concreto de cada componente en lugar de una etiqueta o intervalo genérico:

| Nivel MIAE 2.1 | Componente | Reparto real persona – IA |
| --- | --- | --- |
| Nivel 4 · Cocreación | Arquitectura, memoria acotada y seguridad RGPD | Diseño nacido de la experiencia real del autor operando +50 proyectos, contrastado y refinado en diálogo bidireccional iterativo con el agente. El autor toma todas las decisiones de arquitectura, límites y privacidad. |
| Nivel 4 · Cocreación | Generador estático, diagramas SVG, demo y test de autodiagnóstico | Elaborados en colaboración iterativa con revisión de contenido, estructura, accesibilidad, alojamiento local de fuentes y auditoría de privacidad dirigidos y validados por el autor. |
| Nivel 5 · La persona supervisa | Traducciones multilingües (ES, GL, EU, EN) | Traducciones generadas por IA a partir del original en catalán con validación estructural automática y supervisión general del autor, sin revisión lingüística profesional. |

Herramientas y modelos utilizados: Antigravity (AGY CLI) con modelos de las familias Gemini y Claude Opus, diciembre de 2026.

Nota sobre idiomas: La versión en catalán es la fuente canónica revisada directamente por el autor. Las versiones en castellano, gallego, euskera e inglés son traducciones asistidas por IA (Nivel 5 MIAE) sin corrección profesional; cualquier mejora vía GitHub es bienvenida.

MIAE 2.1: https://jjdeharo.github.io/miae/es/

## Comunidades docentes y contraste práctico

Esta arquitectura y sus necesidades reales de aula y privacidad se han compartido y contrastado activamente con los compañeros y compañeras de dos comunidades docentes en Telegram:

- **[ChatGPT-IA-edu](https://t.me/ChatGPTedu)**: Comunidad docente en Telegram dedicada a la inteligencia artificial en educación, ética, privacidad, recursos y práctica real de aula.
- **[Vibe Coding Educativo](https://t.me/vceduca)**: Comunidad docente en Telegram centrada en el desarrollo de aplicaciones pedagógicas, herramientas abiertas y flujos de trabajo con agentes de IA.

## Inspiración y referencias

- De Haro, J. J. (2026). Memoria expandida: memoria compartida para los agentes de inteligencia artificial del ordenador. https://jjdeharo.github.io/memoria-expandida/
- De Haro, J. J. (2026). Marco para la integración de la IA generativa en las tareas educativas (MIAE 2.1). https://jjdeharo.github.io/miae/es/
- Agentic AI Foundation. Estándar abierto AGENTS.md para instrucciones de proyecto. https://agents.md/
- Anthropic (2026). Documentación de memoria e ingeniería de contexto para agentes. https://code.claude.com/docs/en/memory

## Cómo citar esta obra

```text
Cordones, D. (2026). Arquitectura de Workspace IA: memoria acotada, coordinador determinista y backup 3-2-1 RGPD para agentes de escritorio (versión 1.4.0). https://elcordones.github.io/arquitectura-workspace-ia/es/
```

## Licencias abiertas y tipografías

El código fuente del generador y los scripts del kit se publican bajo licencia libre GNU AGPL v3. Los textos, las plantillas y los diagramas SVG se publican bajo Creative Commons Reconocimiento-CompartirIgual 4.0 Internacional (CC BY-SA 4.0).

Las tipografías Plus Jakarta Sans y JetBrains Mono tienen licencia SIL Open Font License 1.1 y se alojan localmente dentro de este mismo repositorio.

## Privacidad de este sitio web (Cero rastreo)

Este es un sitio web estático alojado en GitHub Pages sin cookies, sin analítica, sin rastreadores y sin peticiones a servidores de terceros: tanto las tipografías WOFF2 como la insignia CC BY-SA se alojan localmente para evitar exponer tu dirección IP a Google Fonts ni a ningún CDN externo.

El único almacenamiento local en el navegador es la preferencia visual de tema claro/oscuro (localStorage: aw_theme). Tanto el cuestionario de autodiagnóstico de 7 preguntas como la demo interactiva del Coordinador se ejecutan 100% en tu navegador y nunca envían ninguna respuesta fuera del dispositivo.

