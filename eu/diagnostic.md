# Autodiagnosi Interaktiboa eta Prompten Katalogoa

> Denek ez dute NAS bat edo 50 biltegi behar. Erantzun 7 galdera azkarri zuretzat egokia denaren —eta aurrezten duzunaren— balorazio zintzoa lortzeko, edo erabili zuzenean auditoria-promptak zure agentearekin.

## Autodiagnosi galdetegia (7 galdera)

Erantzun zure egungo antolaketaren arabera. Kalkulua % 100 zure nabigatzailean egiten da (ez da daturik bidaltzen) eta gomendio modular zintzo bat + zure agenterako prompt pertsonalizatu bat sortzen ditu.

- **1. Zenbat proiektu edo karpeta aktibo mantentzen dituzu normalean?**: 1 eta 5 proiektu artean / 6 eta 15 proiektu artean / 15 proiektu baino gehiago (ekosistema handia)
- **2. Zenbat ekipotatik egiten duzu lan AA agenteekin?**: Ordenagailu bakar batetik / 2 ekipotatik (adib. mahaigainekoa + eramangarria) / Hainbat ekipotatik eta 24/7 babeskopia automatikoa nahi dut
- **3. Nolako datu sentikorrak daude zure karpetetan?**: Kodea edo datu pribaturik gabeko testuak soilik / API gakoak, .env fitxategiak edo MCP konfigurazioak / Datu pertsonalak edo ikasleenak (DBEO/RGPD: .xlsx, .csv, .db)
- **4. Zein AA tresna erabiltzen duzu batez ere?**: Terminaleko agentea (AGY CLI, Claude Code, Codex, Gemini CLI) / AA editorea (Cursor, Windsurf, VS Code + agentea) / Batez ere web txata (baina agente lokalera pasa nahi dut)
- **5. Nola kudeatzen duzu gaur egun saioen arteko memoria?**: Hutsetik hasten naiz edo testuingurua berriro azaltzen dut aldi oro / Jarraibide-fitxategi global bat dut, baina proiektuko ordenarik gabe / Baditut egoera-dokumentuak, baina mugarik gabe hazten eta puzten dira
- **6. Zein da zure traba nagusia une honetan?**: Aste batetik bestera proiektu baten haria galtzea / Begirada batean ez jakitea zer dudan egiteke edo Giten aldatuta / Ekipoak desinkronizatzeko edo GitHubera datu pribatuak isurtzeko beldurra
- **7. Baduzu 24/7 piztuta dagoen hardwarerik babeskopia automatikoetarako?**: Ez dut aparteko zerbitzaririk (PC/eramangarria eta hodeia soilik) / Linux Mini-PC bat edo Raspberry Pi bat SSDarekin / Etxeko NAS bat (Synology, QNAP, TrueNAS edo antzekoa)

## Zure mahaigaineko agenterako 4 prompt estandarren katalogoa

### 1. prompta · Zure ekipoaren auditoria diagnostikoa (Irakurketa hutsa)

```text
Auditatu nire egungo lan-eremua IRAKURKETA HUTSEKO MODUAN (ez sortu eta ez aldatu fitxategirik), https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md erreferentziatzat hartuta.
Aztertu eta aurkeztu taula labur bat honekin:
1. Proiektu-karpeten kopurua eta zeinek duten egoera-dokumentua edo READMEa.
2. Nire jarraibide globalen eta proiektu-egoeraren fitxategien hitz-kontaketa (markatu 2.000 hitz gainditzen dituztenak).
3. Pribatutasun-arriskuak: detektatu ea .env, .xlsx, .csv edo .db fitxategirik dagoen .git duten karpeten barruan eta egiaztatu core.excludesfile konfiguratuta dudan.
4. Gomendio zintzoa: AA Lan-eremuaren Arkitekturaren zein mailak (1., 2., 3. edo 4. mailak) ematen didan baliorik handiena une honetan.
```

### 2. prompta · Puztutako PROJECT_STATUS.md baten galera gabeko trinkotzea (> 2.000 hitz)

```text
Auditatu proiektu honetako PROJECT_STATUS.md fitxategia eta zenbatu zenbat hitz dituen.
2.000 hitz gainditzen baditu, aplikatu GALERA GABEKO (lossless) errotazioa (informazio-galera zero):
1. Mugitu aurreko saioen akta guztiak (azkena izan ezik) eta [x] osatutako atazen zerrenda zaharrak HISTORIC_SESSIONS.md (edo docs/HISTORIC_SESSIONS.md) fitxategira.
2. Utzi PROJECT_STATUS.md fitxategian soilik: Indarrean dauden zehaztapenak, Egoera orokorra, Azken saioa, Gelditu garen puntu zehatza, HISTORIC_SESSIONS.md fitxategirako esteka eta Egiteke dauden atazak [ ] (hitzez hitzeko bikoiztuak ezabatuz, baleude).
3. Egiaztatu hitz-kontaketaren bidez PROJECT_STATUS.md 2.000 hitzetik behera geratzen dela itxi aurretik.
```

### 3. prompta · DBEO eta sekretuen blindaje-auditoria sinkronizatu aurretik

```text
Egin segurtasun-auditoria bat lan-eremu honetan edozein Git sinkronizazio konfiguratu aurretik:
1. Egiaztatu git config --global core.excludesfile ezarpenak baliozko .gitignore_global fitxategi batera seinalatzen duen.
2. Alderatu haren arauak https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt fitxategiarekin.
3. Bilatu tokiko biltegi guztietan ea .env, .xlsx, .csv, .db, .sqlite edo mcp_config.json fitxategiren bat Gitek jarraitzen duen (`git ls-files`).
4. Arriskuak aurkitzen badituzu, proposatu urratsez urratseko konponketa-plana, ezer automatikoki igo edo ezabatu gabe.
```

### 4. prompta · Koordinatzailea (scan_projects.py) nire lan-eremuan ezartzea

```text
Deskargatu https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, berrikusi iturburu-kodea nire aurrean kanpoko mendekotasunik edo bide arrarorik ez duela baieztatzeko, gorde nire lan-eremuko scripts karpetan eta exekutatu lokalean WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md eta WORKSPACE_DASHBOARD.html sortzeko.
Amaitzean, laburbildu Auditoria fitxan detektatutako abisuak.
```

