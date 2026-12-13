# Crèdits, Transparència d'Ús d'IA i Privacitat

> Com s'ha elaborat aquesta guia, quin paper hi ha tingut la IA en cada component, amb quines comunitats docents s'ha contrastat i per què aquest web no envia cap dada teva a tercers.

## Autoria

Arquitectura de Workspace IA és obra de David Cordones (2026), fruit de l'experiència real operant més de 50 projectes educatius, jocs d'aula, utilitats personals i automatització domèstica amb agents d'IA d'escriptori.

Tot el codi font del generador, les plantilles i el kit replicable són públics i auditables al repositori github.com/elCordones/arquitectura-workspace-ia.

## Declaració d'ús d'IA per components (Marc MIAE 2.1)

Seguint el Marc per a la integració de la IA generativa (MIAE 2.1) de Juan José de Haro, declarem el nivell concret de cada component en lloc d'una etiqueta o interval genèric:

| Nivell MIAE 2.1 | Component | Repartiment real persona – IA |
| --- | --- | --- |
| Nivell 4 · Cocreació | Arquitectura, memòria acotada i seguretat RGPD | Disseny nascut de l'experiència real de l'autor operant +50 projectes, contrastat i refinat en diàleg bidireccional iteratiu amb l'agent. L'autor pren totes les decisions d'arquitectura, límits i privacitat. |
| Nivell 4 · Cocreació | Generador estàtic, diagrames SVG, demo i test d'autodiagnosi | Elaborats en col·laboració iterativa amb revisió de contingut, estructura, accessibilitat, allotjament local de fonts i auditoria de privacitat dirigits i validats per l'autor. |
| Nivell 5 · La persona supervisa | Traduccions multilingües (ES, GL, EU, EN) | Traduccions generades per IA a partir de l'original en català amb validació estructural automàtica i supervisió general de l'autor, sense revisió lingüística professional. |

Eines i models utilitzats: Antigravity (AGY CLI) amb models de les famílies Gemini i Claude Opus, desembre de 2026.

Nota sobre idiomes: La versió en català és la font canònica revisada directament per l'autor. Les versions en castellà, gallec, euskera i anglès són traduccions assistides per IA (Nivell 5 MIAE) sense correcció professional; qualsevol millora via GitHub és benvinguda.

MIAE 2.1: https://jjdeharo.github.io/miae/ca/

## Comunitats docents i contrast pràctic

Aquesta arquitectura i les seves necessitats reals d'aula i privacitat s'han compartit i contrastat activament amb els companys i companyes de dues comunitats docents a Telegram:

- **[ChatGPT-IA-edu](https://t.me/ChatGPTedu)**: Comunitat docent a Telegram dedicada a la intel·ligència artificial en educació, ètica, privacitat, recursos i pràctica real d'aula.
- **[Vibe Coding Educativo](https://t.me/vceduca)**: Comunitat docent a Telegram centrada en el desenvolupament d'aplicacions pedagògiques, eines obertes i fluxos de treball amb agents d'IA.

## Inspiració i referències

- De Haro, J. J. (2026). Memòria expandida: memòria compartida per als agents d'intel·ligència artificial de l'ordinador. https://jjdeharo.github.io/memoria-expandida/ca/
- De Haro, J. J. (2026). Marc per a la integració de la IA generativa en les tasques educatives (MIAE 2.1). https://jjdeharo.github.io/miae/ca/
- Agentic AI Foundation. Estàndard obert AGENTS.md per a instruccions de projecte. https://agents.md/
- Anthropic (2026). Documentació de memòria i enginyeria de context per a agents. https://code.claude.com/docs/en/memory

## Com citar aquesta obra

```text
Cordones, D. (2026). Arquitectura de Workspace IA: memòria acotada, coordinador determinista i backup 3-2-1 RGPD per a agents d'escriptori (versió 1.4.0). https://elcordones.github.io/arquitectura-workspace-ia/ca/
```

## Llicències obertes i tipografies

El codi font del generador i els scripts del kit es publiquen sota llicència lliure GNU AGPL v3. Els textos, les plantilles i els diagrames SVG es publiquen sota Creative Commons Reconeixement-CompartirIgual 4.0 Internacional (CC BY-SA 4.0).

Les tipografies Plus Jakarta Sans i JetBrains Mono tenen llicència SIL Open Font License 1.1 i s'allotgen localment dins d'aquest mateix repositori.

## Privacitat d'aquest lloc web (Zero rastreig)

Aquest és un lloc web estàtic allotjat a GitHub Pages sense cookies, sense analítica, sense rastrejadors i sense peticions a servidors de tercers: tant les tipografies WOFF2 com la insígnia CC BY-SA s'allotgen localment per evitar exposar la teva adreça IP a Google Fonts ni a cap CDN extern.

L'únic emmagatzematge local al navegador és la preferència visual de tema clar/fosc (localStorage: aw_theme). Tant el qüestionari d'autodiagnosi de 7 preguntes com la demo interactiva del Coordinador s'executen 100% al teu navegador i mai no envien cap resposta fora del dispositiu.

