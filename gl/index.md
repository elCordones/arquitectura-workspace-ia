# Arquitectura de Workspace para Axentes de IA

> Como pasar de conversas illadas a gobernar máis de 50 proxectos entre sobremesa, portátil e nodo doméstico 24/7: memoria compartida con teito de palabras, panel coordinador sen dependencias e copia 3-2-1 blindada para datos sensibles (RGPD).

## Por que esta arquitectura e como complementa «Memoria expandida»

O ecosistema de Memoria expandida de Juan José de Haro resolveu un problema fundamental: evitar a amnesia dos axentes dentro dun ordenador compartindo perfil, notas e wiki entre ferramentas como Antigravity, Claude Code ou Codex.

Cando o volume medra ata decenas de proxectos reais —no meu caso, +50 proxectos activos entre aplicacións educativas, xogos de aula, automatización doméstica e utilidades persoais traballando con Antigravity (AGY CLI)—, aparecen tres retos novos: ficheiros de estado que se inflan ata miles de palabras, perda de visibilidade global sobre centos de tarefas pendentes e o risco crítico de sincronizar equipos sen expoñer nunca datos escolares (RGPD) nin chaves privadas en GitHub.

Esta guía documenta unha arquitectura modular, probada en produción, contrastada coas comunidades docentes de Telegram ChatGPT-IA-edu e Vibe Coding Educativo, e agnóstica de ferramenta: podes aplicala con AGY CLI, Claude Code, Codex ou Gemini CLI adoptando só o nivel que realmente precises.

> **Se non tes perfil técnico, comeza polo Nivel 1 (sen scripts nin servidor)** Non fai falta montar ningún NAS, nin instalar rclone, nin tocar scripts para tirarlle proveito. Se só queres que o teu axente non perda o fío dun curso ou dunhas cantas aplicacións de aula, comeza polo Nivel 1 (só 3 ficheiros de texto Markdown). Podes comprobar que nivel che convén nun minuto co test de autodiagnose de 7 preguntas.

## Comeza co teu axente en 1 clic

### 1. Auditar o meu sistema — Prompt de auditoría en lectura pura (recomendado para comezar)

```text
Consulta a arquitectura publicada en https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Audita o meu workspace actual EN MODO SÓ LECTURA (sen crear nin modificar ningún ficheiro):
1) Conta cantos proxectos teño e que tamaño (en palabras) teñen os meus ficheiros de estado ou instrucións.
2) Detecta se teño ficheiros sensibles (.env, .xlsx, .csv, .db) expostos sen .gitignore_global.
3) Valora de xeito honesto cal dos 4 niveis modulares me convén adoptar (Nivel 1, 2, 3 ou 4) e que partes NON preciso.
```

### 2. Implantar o Kit — Prompt de implantación modular guiada (v1.1.0)

```text
Quero implantar a Arquitectura de Workspace IA adaptada a min.
Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, descomprímeo nun cartafol temporal, le enteiro INSTALACIO_IA.md e revisa os scripts antes de executar nada.
Pregúntame que nivel modular quero implantar e só os datos que non poidas deducir do meu equipo.
```

### 3. Comprobar versión — Prompt de verificación e actualización segura

```text
Comproba https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json e compárao coa miña instalación local.
Se hai unha versión nova, le novetats.md e ACTUALITZACIO_IA.md, resúmeme os cambios e pídeme confirmación antes de actualizar scripts, conservando intactos o meu perfil, notas e proxectos.
```

## Explora cada peza da arquitectura

- **01 · MEMORIA · [Memoria acoutada e notas compartidas](memoria.md)**: Regra 350 / 400 / 2.000 palabras, rotación lossless a HISTORIC_SESSIONS.md e por que ter 50 proxectos non multiplica o consumo de contexto.
- **02 · GOBERNANZA · [Coordinador do Workspace (+ Demo)](coordinador.md)**: Un só script Python sen dependencias xera JSON, Markdown e Dashboard HTML con semáforo Git, auditoría e prompt CLI en 1 clic.
- **03 · SEGURIDADE · [Sincronización 3-2-1 e blindaxe RGPD](sincronitzacio.md)**: Dobre canle GitHub Privado + rclone, .gitignore_global, opcións de nodo 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) e snapshots Btrfs/ZFS.
- **04 · DECISIÓN · [Autodiagnose interactiva e Prompts](diagnostic.md)**: Test de 7 preguntas para decidir unha adopción parcial ou total + xerador de prompt á medida para calquera axente de escritorio.

## Glosario rápido para docentes e perfís non técnicos

Definición sinxela dos termos técnicos que aparecen ao longo da guía:

- **Axente de escritorio / CLI**: Un asistente de IA (como AGY CLI, Claude Code, Codex ou Gemini CLI) que traballa directamente dentro dos cartafois do teu ordenador, non só nun chat web.
- **Git e repositorio**: Sistema que garda o historial de cambios do código e dos ficheiros de texto, permitindo sincronizalos entre ordenadores e volver atrás se fai falta.
- **.gitignore_global**: Ficheiro de regras globais que impide automaticamente que Git suba nunca arquivos sensibles (.env, follas de cálculo de alumnado, chaves) a GitHub.
- **rclone**: Ferramenta libre de liña de ordes para copiar selectivamente ficheiros privados cara á túa nube (Google Drive, Nextcloud, S3) separados do código.
- **Slug e projects-map.json**: Nome simplificado sen acentos nin espazos que emprega GitHub para unha URL; o ficheiro projects-map.json traduce ese nome cara ao teu cartafol real.
- **Nodo 24/7 / NAS**: Un pequeno servidor doméstico aceso todo o día (NAS Synology/QNAP, Mini-PC ou Raspberry Pi) que mantén unha copia sincronizada automaticamente.
- **Snapshots (Btrfs / ZFS)**: Instantáneas inmutables do disco que permiten recuperar ficheiros de horas ou días atrás en segundos ante un borrado accidental ou ransomware.
- **Client ID OAuth**: Identificador propio e gratuíto que se crea en Google Cloud para que rclone conecte co teu Google Drive sen depender dunha chave compartida.
