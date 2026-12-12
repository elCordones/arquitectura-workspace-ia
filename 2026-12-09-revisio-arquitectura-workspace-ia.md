# Revisió d'«Arquitectura de Workspace IA» (v1.2.0)

09-12-2026 · Revisió encarregada per Juan José de Haro i feta amb Claude (Opus 5.5 i Fable 5.2)

Revisió de la guia publicada a <https://elcordones.github.io/arquitectura-workspace-ia/ca/> i del kit descarregable (`arquitectura-workspace-ia-kit.zip`, fitxers amb data 07-12-2026). Recull només el que s'ha pogut comprovar; cada punt diu on és, com s'ha comprovat i una proposta d'arranjament.

## Resum

La guia és una feina seriosa i el seu plantejament és sòlid. El **nivell 1** (fitxers de text amb sostre de paraules) es pot recomanar tal com està. El **nivell 2** (Coordinador) funciona, amb tres detalls que convindria arreglar (punts 6 a 8). Els **nivells 3 i 4** (sincronització) tenen cinc problemes al kit publicat (punts 1 a 5) que poden portar al que la guia vol evitar: dades de l'alumnat o claus a GitHub, o fitxers privats sense cap còpia. Convindria resoldre'ls abans de recomanar aquests nivells a docents sense perfil tècnic.

| Núm. | Què passa | Fitxer | Gravetat |
|---|---|---|---|
| 1 | Puja tots els repositoris sense comprovar que la llista d'ignorats està activa | `sync-windows.ps1` | Alta |
| 2 | La còpia privada no va xifrada | `sync-*.{ps1,sh}`, `PROFILE_TEMPLATE.md` | Alta |
| 3 | La llista d'ignorats atrapa fitxers legítims, i alguns queden sense cap còpia | `gitignore_global.txt`, `rclone-filter.txt` | Mitjana |
| 4 | El que s'esborra torna, i els canvis simultanis es perden sense avís | `sync-*.{ps1,sh}` | Mitjana |
| 5 | L'script de Windows no clona projectes ni puja el perfil i les notes | `sync-windows.ps1` | Mitjana |
| 6 | El Coordinador només entén els rètols en català | `scan_projects.py` | Mitjana |
| 7 | Avisos falsos al nivell 2 | `scan_projects.py` | Baixa |
| 8 | Si Git triga més de 3 segons, el projecte surt com a net | `scan_projects.py` | Baixa |
| 9 | Enllaços trencats al tauler en Markdown | `scan_projects.py` | Baixa |
| 10 | Incoherències de versions i de textos | diversos | Baixa |

## Què s'ha revisat i com

- **Llegit sencer:** les nou pàgines en català (versió Markdown), `LLMS.md`, `VERSION.json`, els onze fitxers del kit i el `PROJECT_STATUS.md` i l'historial del repositori públic. De la versió en castellà, la portada, la memòria, el test i els crèdits.
- **Executat:** `scan_projects.py` sobre carpetes de prova (3 i 50 projectes), i les ordres de Git i de rclone que fan servir els scripts de sincronització, amb carpetes locals fent de núvol.
- **No executat:** `sync-windows.ps1` (no hi havia Windows a mà) ni `sync-nas.sh` (canvia la configuració global de Git). D'aquests dos s'han llegit les ordres i s'han reproduït per separat.
- **Web:** la portada en català s'ha obert amb Chromium, Firefox i WebKit, en escriptori, mòbil i tauleta, en clar i en fosc: sense errors de JavaScript, recursos que fallin ni desbordament horitzontal.

## Punts forts

- La matriu de maduresa diu què està consolidat i què no, i el test d'autodiagnosi desaconsella muntar més del que cal.
- El primer prompt només llegeix i no modifica res, i els altres demanen revisar els scripts abans d'executar-los.
- La web no fa cap petició a tercers (comprovat) i declara l'ús d'IA per components.
- El sostre de paraules amb arxiu fred és una bona solució, recolzada en un cas mesurat (16.000 → 1.705 paraules).
- La descripció que fa de Memòria expandida és fidel, amb el matís del punt 10.
- L'avís sobre el `client_id` compartit de rclone per a Google Drive és correcte: la [documentació de rclone](https://rclone.org/drive/) diu que deixarà de funcionar durant el 2026.

## Sincronització (nivells 3 i 4)

### 1. `sync-windows.ps1` puja tots els repositoris sense comprovar la llista d'ignorats

**Què passa.** A cada repositori, públic o privat, l'script fa `git add .`, `git commit` i `git push` (línies 48-50). No comprova ni activa `core.excludesfile`; `sync-nas.sh` sí que l'activa (línia 30). Tota la protecció depèn que la persona hagi fet abans, a mà, el pas 3.1 d'`INSTALACIO_IA.md`.

**Com s'ha comprovat.** Amb les mateixes ordres de Git, en un repositori amb `.env` i `alumnat.csv` i sense `core.excludesfile`, tots dos fitxers queden dins del commit:

```bash
git init -q && echo "CLAU=123" > .env && echo "nom,nota" > alumnat.csv
git add . && git commit -qm "sync" && git ls-files   # .env  alumnat.csv
```

**Proposta.** L'script podria comprovar a l'inici que `git config --global core.excludesfile` apunta a un fitxer que existeix i aturar-se si no és així. També podria revisar, abans del `git add`, que no hi ha cap fitxer dels tipus sensibles a punt d'entrar al commit.

### 2. La còpia privada no va xifrada

**Què passa.** Els secrets i els fulls de l'alumnat es copien al núvol amb `rclone copy`, sense xifrar. Ni la web ni el kit esmenten `rclone crypt`. En canvi, `PROFILE_TEMPLATE.md` (línia 14) parla d'un «canal privat encriptat».

**Proposta.** Es podria definir el destí com un remot `crypt` de rclone damunt del núvol triat, de manera que les dades hi arribin xifrades, o recomanar un destí propi (Nextcloud, WebDAV). Si no, convindria treure «encriptat» de la plantilla.

### 3. La llista d'ignorats atrapa fitxers legítims, i alguns queden sense cap còpia

**Què passa.** Dues coses:

- Els patrons `*secret*`, `*credential*`, `*.csv`, `*.xlsx` i `*.db` de `gitignore_global.txt` també exclouen fitxers que no són sensibles, i Git no n'avisa.
- El que exclouen `*secret*`, `*credential*`, `*.pem`, `*.key` i `rclone.conf` no és a `rclone-filter.txt`. Aquests fitxers no van a GitHub ni al núvol: només queden a l'ordinador.

**Com s'ha comprovat.** Amb `git check-ignore` i la llista del kit, queden exclosos `secretaria.html`, `credentials-ajuda.md`, `dades_exemple.csv` i `preguntes.xlsx`. Amb `rclone lsf --filter-from rclone-filter.txt`, d'una carpeta amb aquests fitxers, `clau.pem` i `.env`, només es copien `.env`, `dades_exemple.csv` i `preguntes.xlsx`.

**Proposta.** Es podrien acotar els patrons massa amplis (per exemple, treure `*secret*` i `*credential*` o substituir-los per noms concrets) i afegir `*.pem` i `*.key` al filtre de rclone. La guia podria explicar que les dades d'exemple d'una aplicació es recuperen amb una línia `!dades_exemple.csv` al `.gitignore` del projecte (comprovat: té prioritat sobre la llista global).

### 4. El que s'esborra torna, i els canvis simultanis es perden sense avís

**Què passa.** Els dos scripts fan `rclone copy --update` en els dos sentits (`sync-windows.ps1`, línies 59 i 62; `sync-nas.sh`, línies 50-51). `copy` no esborra mai res al destí, i `--update` es queda amb el fitxer més recent.

**Com s'ha comprovat.** Amb carpetes locals fent de PC, portàtil i núvol:

- S'esborra `alumnat.csv` al PC i se sincronitza: el fitxer torna a aparèixer. És el mateix «efecte bumerang» que la guia descriu per a Git, però amb dades personals, que s'han de poder suprimir del tot.
- Es canvia el mateix fitxer al PC i, després, al portàtil. En sincronitzar tots dos, el canvi del PC desapareix sense cap avís.

**Proposta.** Es podria valorar `rclone bisync`, que propaga els esborrats i conserva les dues versions quan hi ha conflicte. Com a mínim, la guia podria explicar com s'esborra de debò un fitxer (al núvol i a cada equip).

### 5. `sync-windows.ps1` no clona projectes ni puja el perfil i les notes

**Què passa.**

- La capçalera diu que sincronitza els projectes «via config/projects-map.json», però `$mapFile` es defineix a la línia 24 i no es fa servir enlloc. L'script només recorre les carpetes que ja existeixen: en un portàtil nou no clona res. La pàgina de sincronització diu que un portàtil perdut «es recupera clonant el mapa de repositoris».
- De `workspace-config` només fa `git pull` (línia 33), i el bucle de pujada l'exclou (línia 40). Els canvis de `PROFILE.md` i de les notes no arriben als altres equips si no es pugen a mà.

**Proposta.** Es podria portar a PowerShell el bucle de clonació de `sync-nas.sh` (línies 35-46) i afegir la pujada de `workspace-config` als modes `push` i `sync`. Sembla que la versió publicada és una adaptació de la que es fa servir en producció; convindria provar el kit tal com es descarrega, en un equip net.

## Coordinador (nivell 2)

### 6. `scan_projects.py` només entén els rètols en català

**Què passa.** Les expressions regulars busquen «Darrera sessió», «Estat general» i «Punt exacte on ens hem quedat» (línies 208, 217 i 239). La web és en cinc idiomes, però el kit és únic. El prompt de compactació en castellà demana deixar «Estado general» i «Punto exacto donde nos quedamos», que l'script no reconeix.

**Com s'ha comprovat.** Amb un `PROJECT_STATUS.md` en castellà (`- **Estado general**: …`, `- **Punto exacto donde nos quedamos**: …`), el tauler mostra «Falta Estat General» i «Falta Punt de Control / Checkpoint» i deixa el resum buit. El mateix fitxer en català es llegeix bé.

**Proposta.** Les expressions podrien acceptar els rètols dels cinc idiomes. L'alternativa seria que les traduccions indiquessin que els rètols s'han de mantenir en català.

### 7. Avisos falsos al nivell 2

**Què passa.** Tot projecte que no sigui `local_only` rep l'avís «Sense entrada a projects-map.json» (línia 183), i «Sense repositori Git» si no té `.git` (línia 181). Qui adopta el nivell 2 sense sincronització no té `projects-map.json`, de manera que tots els projectes surten a la pestanya Auditoria.

**Com s'ha comprovat.** Amb tres projectes de prova correctes i sense `projects-map.json`, tots tres surten amb avís.

**Proposta.** L'avís del mapa es podria mostrar només quan `projects-map.json` existeix.

### 8. Si Git triga més de 3 segons, el projecte surt com a net

**Què passa.** Cada consulta a Git té `timeout=3` (línies 106, 119, 133 i 144) dins d'un `try/except` que no fa res. Si `git status` triga més o falla, el comptador de canvis es queda a zero i el semàfor diu que no hi ha res pendent.

**Com s'ha comprovat.** Un projecte amb 2 canvis sense desar surt amb 2 canvis. Amb un `git status` alentit a 4 segons, el mateix projecte surt amb 0.

**Proposta.** El resultat podria distingir «sense canvis» de «no s'ha pogut consultar» i mostrar-ho al tauler.

### 9. Enllaços trencats al tauler en Markdown

**Què passa.** `WORKSPACE_DASHBOARD.md` enllaça cada projecte amb la ruta tal qual (línia 419). Amb la taxonomia que proposa la guia, les rutes tenen espais (`[EDU - Catala](EDU - Catala/PROJECT_STATUS.md)`), i un enllaç de Markdown amb espais a la ruta no és vàlid.

**Proposta.** La ruta es podria posar entre `<` i `>` o codificar els espais com a `%20`.

## Coherència dels textos

### 10. Incoherències de versions i de textos

- **Versions.** `INSTALACIO_IA.md` i `ACTUALITZACIO_IA.md` diuen «v1.0.0» i el diagrama de la portada, «v1.0», quan la guia és la 1.2.0. A més, res del que s'instal·la desa quina versió és, i el prompt «Comprovar versió» demana comparar-la amb la instal·lació local. Es podria afegir una constant de versió a `scan_projects.py` o un fitxer `VERSION` a `workspace-config`.
- **Nivell 1.** La portada diu «només 3 fitxers de text Markdown»; `INSTALACIO_IA.md` en dona quatre plantilles.
- **Sostre del tauler.** `WORKSPACE_DASHBOARD.md` s'anuncia com a «< 2.000 paraules», però el codi només retalla cada resum a 130 caràcters, sense límit global. Amb 50 projectes de prova en van sortir 2.006.
- **Comparació amb Memòria expandida.** La pàgina de memòria contraposa el manteniment determinista amb el repàs diari. Convindria afegir-hi que Memòria expandida també [mesura cada document](https://jjdeharo.github.io/memoria-expandida/ca/repaso.html) amb un límit i un objectiu de paraules, i que en aquesta arquitectura la compactació també la fa l'agent: l'script només avisa.
- **Referència.** «Anthropic (2026). Documentació de memòria i enginyeria de context per a agents» enllaça la portada de la documentació; es podria enllaçar la pàgina concreta.
- **Maquetació.** Al requadre «Si no tens perfil tècnic», «Nivell 1» salta a una línia pròpia enmig de la frase, en escriptori i en mòbil.

## Suggeriment

La regla «al tancament de sessió, actualitza `PROJECT_STATUS.md`» depèn que l'agent ho faci, i sovint una sessió s'acaba sense avís (es tanca la finestra o s'esgota el context). La matriu de maduresa ja ho reconeix («requereix disciplina»). El Coordinador ja llegeix la data de la darrera sessió anotada i la del darrer commit: podria avisar quan hi ha commits posteriors a la darrera sessió, sense cost de tokens.
