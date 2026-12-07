# Arquitectura de Workspace per a Agents d'IA

> Com passar de converses aïllades a governar més de 50 projectes entre sobretaula, portàtil i node domèstic 24/7: memòria compartida amb sostre de paraules, tauler coordinador sense dependències i còpia 3-2-1 blindada per a dades sensibles (RGPD).

## Per què aquesta arquitectura i com complementa «Memòria expandida»

L'ecosistema de Memòria expandida de Juan José de Haro va resoldre un problema fonamental: evitar l'amnèsia dels agents dins d'un ordinador compartint perfil, notes i wiki entre eines com Antigravity, Claude Code o Codex.

Quan el volum creix fins a desenes de projectes reals —en el meu cas, +50 projectes actius entre aplicacions educatives, jocs d'aula, automatització domèstica i utilitats personals treballant amb Antigravity (AGY CLI)—, apareixen tres reptes nous: fitxers d'estat que s'inflen fins a milers de paraules, pèrdua de visibilitat global sobre centenars de tasques pendents i el risc crític de sincronitzar equips sense exposar mai dades escolars (RGPD) ni claus privades a GitHub.

Aquesta guia documenta una arquitectura modular, provada en producció, contrastada amb les comunitats docents de Telegram ChatGPT-IA-edu i Vibe Coding Educativo, i agnòstica d'eina: pots aplicar-la amb AGY CLI, Claude Code, Codex o Gemini CLI adoptant només el nivell que realment necessitis.

> **Si no tens perfil tècnic, comença pel Nivell 1 (sense scripts ni servidor)** No cal muntar cap NAS, ni instal·lar rclone, ni tocar scripts per treure'n profit. Si només vols que el teu agent no perdi el fil d'un curs o d'unes quantes aplicacions d'aula, comença pel Nivell 1 (només 3 fitxers de text Markdown). Pots comprovar quin nivell et convé en 1 minut amb el test d'autodiagnosi de 7 preguntes.

## Comença amb el teu agent en 1 clic

### 1. Auditar el meu sistema — Prompt d'auditoria en lectura pura (recomanat per començar)

```text
Consulta l'arquitectura publicada a https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Audita el meu workspace actual EN MODE NOMÉS LECTURA (sense crear ni modificar cap fitxer):
1) Compta quants projectes tinc i quina mida (en paraules) tenen els meus fitxers d'estat o instruccions.
2) Detecta si tinc fitxers sensibles (.env, .xlsx, .csv, .db) exposats sense .gitignore_global.
3) Valora de manera honesta quin dels 4 nivells modulars em convé adoptar (Nivell 1, 2, 3 o 4) i quines parts NO em calen.
```

### 2. Implantar el Kit — Prompt d'implantació modular guiada (v1.1.0)

```text
Vull implantar l'Arquitectura de Workspace IA adaptada a mi.
Descarrega https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, descomprimeix-lo en una carpeta temporal, llegeix sencer INSTALACIO_IA.md i revisa els scripts abans d'executar res.
Pregunta'm quin nivell modular vull implantar i només les dades que no puguis deduir del meu equip.
```

### 3. Comprovar versió — Prompt de verificació i actualització segura

```text
Comprova https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json i compara'l amb la meva instal·lació local.
Si hi ha una versió nova, llegeix novetats.md i ACTUALITZACIO_IA.md, resumeix-me els canvis i demana'm confirmació abans d'actualitzar scripts, conservant intactes el meu perfil, notes i projectes.
```

## Explora cada peça de l'arquitectura

- **01 · MEMÒRIA · [Memòria acotada i notes compartides](memoria.md)**: Regla 350 / 400 / 2.000 paraules, rotació lossless a HISTORIC_SESSIONS.md i per què tenir 50 projectes no multiplica el consum de context.
- **02 · GOVERNANÇA · [Coordinador del Workspace (+ Demo)](coordinador.md)**: Un sol script Python sense dependències genera JSON, Markdown i Dashboard HTML amb semàfor Git, auditoria i prompt CLI en 1 clic.
- **03 · SEGURETAT · [Sincronització 3-2-1 i blindatge RGPD](sincronitzacio.md)**: Doble canal GitHub Privat + rclone, .gitignore_global, opcions de node 24/7 (NAS Synology/QNAP, Mini-PC, Raspberry Pi) i snapshots Btrfs/ZFS.
- **04 · DECISIÓ · [Autodiagnosi interactiva i Prompts](diagnostic.md)**: Test de 7 preguntes per decidir una adopció parcial o total + generador de prompt a mida per a qualsevol agent d'escriptori.

## Glossari ràpid per a docents i perfils no tècnics

Definició planera dels termes tècnics que apareixen al llarg de la guia:

- **Agent d'escriptori / CLI**: Un assistent d'IA (com AGY CLI, Claude Code, Codex o Gemini CLI) que treballa directament dins les carpetes del teu ordinador, no només en un xat web.
- **Git i repositori**: Sistema que desa l'historial de canvis del codi i dels fitxers de text, permetent sincronitzar-los entre ordinadors i tornar enrere si cal.
- **.gitignore_global**: Fitxer de regles globals que impedeix automàticament que Git pugi mai arxius sensibles (.env, fulls de càlcul d'alumnat, claus) a GitHub.
- **rclone**: Eina lliure de línia d'ordres per copiar selectivament fitxers privats cap al teu núvol (Google Drive, Nextcloud, S3) separats del codi.
- **Slug i projects-map.json**: Nom simplificat sense accents ni espais que fa servir GitHub per a una URL; el fitxer projects-map.json tradueix aquest nom cap a la teva carpeta real.
- **Node 24/7 / NAS**: Un petit servidor domèstic encès tot el dia (NAS Synology/QNAP, Mini-PC o Raspberry Pi) que manté una còpia sincronitzada automàticament.
- **Snapshots (Btrfs / ZFS)**: Instantànies immutables del disc que permeten recuperar fitxers d'hores o dies enrere en segons davant d'un esborrat accidental o ransomware.
- **Client ID OAuth**: Identificador propi i gratuït que es crea a Google Cloud perquè rclone connecti amb el teu Google Drive sense dependre d'una clau compartida.
