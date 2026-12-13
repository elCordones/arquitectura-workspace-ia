# Arquitectura de Workspace para Axentes de IA

> Como pasar de conversas illadas a gobernar máis de 50 proxectos entre sobremesa, portátil e nodo doméstico 24/7: memoria compartida con teito de palabras, panel coordinador sen dependencias e copia 3-2-1 blindada para datos sensibles (RGPD).

## Por que esta arquitectura e como complementa «Memoria expandida»

O ecosistema de Memoria expandida de Juan José de Haro resolveu un problema fundamental: evitar a amnesia dos axentes dentro dun ordenador compartindo perfil, notas e wiki entre ferramentas como Antigravity, Claude Code ou Codex.

Cando o volume medra ata decenas de proxectos reais —no meu caso, +50 proxectos activos entre aplicacións educativas, xogos de aula, automatización doméstica e utilidades persoais traballando con Antigravity (AGY CLI)—, aparecen tres retos novos: ficheiros de estado que se inflan ata miles de palabras, perda de visibilidade global sobre centos de tarefas pendentes e o risco crítico de sincronizar equipos sen expoñer nunca datos escolares (RGPD) nin chaves privadas en GitHub.

Esta guía documenta unha arquitectura modular, probada en produción, contrastada coas comunidades docentes de Telegram ChatGPT-IA-edu e Vibe Coding Educativo, e agnóstica de ferramenta: podes aplicala con AGY CLI, Claude Code, Codex ou Gemini CLI adoptando só o nivel que realmente precises.

> **Se non tes perfil técnico, comeza polo Nivel 1 (sen scripts nin servidor)** Non fai falta montar ningún NAS, nin instalar rclone, nin tocar scripts para tirarlle proveito. Se só queres que o teu axente non perda o fío dun curso ou dunhas cantas aplicacións de aula, comeza polo Nivel 1 (só 4 ficheiros curtos de texto Markdown en 3 capas). Podes comprobar que nivel che convén nun minuto co test de autodiagnose de 7 preguntas.

## Comeza co teu axente en 1 clic

### 1. Auditar o meu sistema — Prompt de auditoría en lectura pura (recomendado para comezar)

```text
Consulta a arquitectura publicada en https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Audita o meu workspace actual EN MODO SÓ LECTURA (sen crear nin modificar ningún ficheiro):
1) Conta cantos proxectos teño e que tamaño (en palabras) teñen os meus ficheiros de estado ou instrucións.
2) Detecta se teño ficheiros sensibles (.env, .xlsx, .csv, .db) expostos sen .gitignore_global.
3) Valora de xeito honesto cal dos 4 niveis modulares me convén adoptar (Nivel 1, 2, 3 ou 4) e que partes NON preciso.
```

### 2. Implantar o Kit — Prompt de implantación modular guiada (v1.4.0)

```text
Quero implantar a Arquitectura de Workspace IA adaptada a min.
Descarga https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, descomprímeo nun cartafol temporal, le enteiro INSTALACIO_IA.md e revisa os scripts antes de executar nada.
Pregúntame que nivel modular quero implantar e só os datos que non poidas deducir do meu equipo.
```

### 3. Comprobar versión — Prompt de verificación e actualización segura

```text
Comproba https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json e compárao coa miña instalación local (executa scan_projects.py --version ou revisa kit_version en WORKSPACE_INDEX.json).
Se hai unha versión nova, le novetats.md e ACTUALITZACIO_IA.md, resúmeme os cambios e pídeme confirmación antes de actualizar scripts, conservando intactos o meu perfil, notas e proxectos.
```

## Explora cada peza da arquitectura

- **01 · MEMORIA · [Memoria acoutada e notas compartidas](memoria.md)**: Regra 350 / 400 / 2.000 palabras, rotación lossless a HISTORIC_SESSIONS.md e por que ter 50 proxectos non multiplica o consumo de contexto.
- **02 · GOBERNANZA · [Coordinador do Workspace (+ Demo)](coordinador.md)**: Un só script Python sen dependencias xera JSON, Markdown e Dashboard HTML con semáforo Git, auditoría e prompt CLI en 1 clic.
- **03 · SEGURIDADE · [Sincronización 3-2-1 e blindaxe RGPD](sincronitzacio.md)**: Dobre canle GitHub Privado + rclone, .gitignore_global, opcións de nodo 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) e snapshots Btrfs/ZFS.
- **04 · DECISIÓN · [Autodiagnose interactiva e Prompts](diagnostic.md)**: Test de 7 preguntas para decidir unha adopción parcial ou total + xerador de prompt á medida para calquera axente de escritorio.

## Glosario multinivel do corpus (33 termos)

Ao longo de toda a guía, os termos técnicos aparecen marcados cun subliñado punteado discreto: pasa o rato ou tócaos para ler unha definición sinxela sen perder o fío, ou explora o glosario completo filtrable por nivel de lectura.

- [Explorar o Glosario completo (33 termos por niveis) →](glossari.md)
