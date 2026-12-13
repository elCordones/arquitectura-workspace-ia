# Créditos, Transparencia de Uso de IA e Privacidade

> Como se elaborou esta guía, que papel tivo a IA en cada compoñente, con que comunidades docentes se contrastou e por que este sitio web non envía ningún dato teu a terceiros.

## Autoría

Arquitectura de Workspace IA é obra de David Cordones (2026), froito da experiencia real operando máis de 50 proxectos educativos, xogos de aula, utilidades persoais e automatización doméstica con axentes de IA de escritorio.

Todo o código fonte do xerador, os modelos e o kit replicable son públicos e auditables no repositorio github.com/elCordones/arquitectura-workspace-ia.

## Declaración de uso de IA por compoñentes (Marco MIAE 2.1)

Seguindo o Marco para a integración da IA xenerativa (MIAE 2.1) de Juan José de Haro, declaramos o nivel concreto de cada compoñente en lugar dunha etiqueta ou intervalo xenérico:

| Nivel MIAE 2.1 | Compoñente | Reparto real persoa – IA |
| --- | --- | --- |
| Nivel 4 · Cocreación | Arquitectura, memoria acoutada e seguridade RGPD | Deseño nado da experiencia real do autor operando +50 proxectos, contrastado e refinado en diálogo bidireccional iterativo co axente. O autor toma todas as decisións de arquitectura, límites e privacidade. |
| Nivel 4 · Cocreación | Xerador estático, diagramas SVG, demo e test de autodiagnose | Elaborados en colaboración iterativa con revisión de contido, estrutura, accesibilidade, aloxamento local de fontes e auditoría de privacidade dirixidos e validados polo autor. |
| Nivel 5 · A persoa supervisa | Traducións multilingües (ES, GL, EU, EN) | Traducións xeradas por IA a partir do orixinal en catalán con validación estrutural automática e supervisión xeral do autor, sen revisión lingüística profesional. |

Ferramentas e modelos utilizados: Antigravity (AGY CLI) con modelos das familias Gemini e Claude Opus, decembro de 2026.

Nota sobre idiomas: A versión en catalán é a fonte canónica revisada directamente polo autor. As versións en castelán, galego, éuscaro e inglés son traducións asistidas por IA (Nivel 5 MIAE) sen corrección profesional; calquera mellora vía GitHub é benvida.

MIAE 2.1: https://jjdeharo.github.io/miae/gl/

## Comunidades docentes e contraste práctico

Esta arquitectura e as súas necesidades reais de aula e privacidade compartíronse e contrastáronse activamente cos compañeiros e compañeiras de dúas comunidades docentes en Telegram:

- **[ChatGPT-IA-edu](https://t.me/ChatGPTedu)**: Comunidade docente en Telegram dedicada á intelixencia artificial en educación, ética, privacidade, recursos e práctica real de aula.
- **[Vibe Coding Educativo](https://t.me/vceduca)**: Comunidade docente en Telegram centrada no desenvolvemento de aplicacións pedagóxicas, ferramentas abertas e fluxos de traballo con axentes de IA.

## Inspiración e referencias

- De Haro, J. J. (2026). Memoria expandida: memoria compartida para os axentes de intelixencia artificial do ordenador. https://jjdeharo.github.io/memoria-expandida/gl/
- De Haro, J. J. (2026). Marco para a integración da IA xenerativa nas tarefas educativas (MIAE 2.1). https://jjdeharo.github.io/miae/gl/
- Agentic AI Foundation. Estándar aberto AGENTS.md para instrucións de proxecto. https://agents.md/
- Anthropic (2026). Documentación de memoria e enxeñaría de contexto para axentes. https://code.claude.com/docs/en/memory

## Como citar esta obra

```text
Cordones, D. (2026). Arquitectura de Workspace IA: memoria acoutada, coordinador determinista e backup 3-2-1 RGPD para axentes de escritorio (versión 1.4.0). https://elcordones.github.io/arquitectura-workspace-ia/gl/
```

## Licenzas abertas e tipografías

O código fonte do xerador e os scripts do kit publícanse baixo licenza libre GNU AGPL v3. Os textos, os modelos e os diagramas SVG publícanse baixo Creative Commons Recoñecemento-CompartirIgual 4.0 Internacional (CC BY-SA 4.0).

As tipografías Plus Jakarta Sans e JetBrains Mono teñen licenza SIL Open Font License 1.1 e alóxanse localmente dentro deste mesmo repositorio.

## Privacidade deste sitio web (Cero rastrexo)

Este é un sitio web estático aloxado en GitHub Pages sen cookies, sen analítica, sen rastrexadores e sen peticións a servidores de terceiros: tanto as tipografías WOFF2 como a insignia CC BY-SA alóxanse localmente para evitar expoñer o teu enderezo IP a Google Fonts nin a ningún CDN externo.

O único almacenamento local no navegador é a preferencia visual de tema claro/escuro (localStorage: aw_theme). Tanto o cuestionario de autodiagnose de 7 preguntas como a demo interactiva do Coordinador execútanse 100% no teu navegador e nunca envían ningunha resposta fóra do dispositivo.

