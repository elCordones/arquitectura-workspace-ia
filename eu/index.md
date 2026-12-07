# AA Agenteentzako Lan-eremuaren Arkitektura

> Nola igaro elkarrizketa isolatuetatik 50 proiektu baino gehiago gobernatzera mahaigainekoaren, eramangarriaren eta 24/7 etxeko nodoaren artean: hitz-mugadun memoria partekatua, mendekotasunik gabeko aginte-taula koordinatzailea eta datu sentikorrentzako (DBEO) blindatutako 3-2-1 babeskopia.

## Zergatik arkitektura hau eta nola osatzen duen «Memoria hedatua»

Juan José de Haroren Memoria hedatua ekosistemak funtsezko arazo bat ebatzi zuen: ordenagailu baten barruan agenteen amnesia saihestea, Antigravity, Claude Code edo Codex bezalako tresnen artean profila, oharrak eta wikia partekatuz.

Bolumena dozenaka proiektu errealetara hazten denean —nire kasuan, +50 proiektu aktibo hezkuntza-aplikazioen, gelako jokoen, etxeko automatizazioaren eta tresna pertsonalen artean, Antigravity (AGY CLI) erabiliz—, hiru erronka berri agertzen dira: milaka hitzetaraino puzten diren egoera-fitxategiak, egiteke dauden ehunka atazaren ikuspegi globala galtzea eta ekipoak sinkronizatzean ikastetxeko datuak (DBEO/RGPD) edo gako pribatuak GitHubera agerian uzteko arrisku kritikoa.

Gida honek ekoizpenean probatutako, Telegrameko ChatGPT-IA-edu eta Vibe Coding Educativo irakasle-komunitateekin kontrastatutako eta tresnarekiko agnostikoa den arkitektura modular bat dokumentatzen du: AGY CLI, Claude Code, Codex edo Gemini CLI tresnekin aplika dezakezu, eta benetan behar duzun maila soilik ezarri.

> **Profil teknikorik ez baduzu, hasi 1. mailatik (scriptik eta zerbitzaririk gabe)** Ez duzu NASik muntatu, rclone instalatu edo scriptik ukitu behar etekina ateratzeko. Zure agenteak ikastaro baten edo gelako aplikazio batzuen haria ez galtzea soilik nahi baduzu, hasi 1. mailatik (3 Markdown testu-fitxategi besterik ez). Minutu 1ean egiazta dezakezu zein maila komeni zaizun 7 galderako autodiagnosi-testarekin.

## Hasi zure agentearekin klik bakarrean

### 1. Nire sistema auditatu — Irakurketa hutseko auditoria-prompta (hasteko gomendatua)

```text
Kontsultatu https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md helbidean argitaratutako arkitektura.
Auditatu nire egungo lan-eremua IRAKURKETA HUTSEKO MODUAN (fitxategirik sortu edo aldatu gabe):
1) Zenbatu zenbat proiektu ditudan eta zer tamaina (hitzetan) duten nire egoera- edo jarraibide-fitxategiek.
2) Detektatu ea fitxategi sentikorrak (.env, .xlsx, .csv, .db) .gitignore_global gabe agerian ditudan.
3) Baloratu modu zintzoan 4 maila modularretatik zein komeni zaidan ezartzea (1., 2., 3. edo 4. maila) eta zein zati EZ ditudan behar.
```

### 2. Kita ezarri — Ezarpen modular gidaturako prompta (v1.1.0)

```text
Nire beharretara egokitutako AA Lan-eremuaren Arkitektura ezarri nahi dut.
Deskargatu https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, deskonprimatu aldi baterako karpeta batean, irakurri INSTALACIO_IA.md osorik eta berrikusi scriptak ezer exekutatu aurretik.
Galdetu zein maila modular ezarri nahi dudan, eta nire ekipotik ondorioztatu ezin ditzakezun datuak soilik.
```

### 3. Bertsioa egiaztatu — Egiaztapen eta eguneratze segururako prompta

```text
Egiaztatu https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json eta alderatu nire instalazio lokalarekin.
Bertsio berri bat badago, irakurri novetats.md eta ACTUALITZACIO_IA.md, laburbildu aldaketak eta eskatu nire baieztapena scriptak eguneratu aurretik, nire profila, oharrak eta proiektuak bere horretan mantenduz.
```

## Arakatu arkitekturaren pieza bakoitza

- **01 · MEMORIA · [Memoria mugatua eta ohar partekatuak](memoria.md)**: 350 / 400 / 2.000 hitzeko araua, HISTORIC_SESSIONS.md fitxategira egindako galera gabeko errotazioa eta 50 proiektu izateak testuinguru-kontsumoa zergatik ez duen biderkatzen.
- **02 · GOBERNANTZA · [Lan-eremuaren Koordinatzailea (+ Demoa)](coordinador.md)**: Mendekotasunik gabeko Python script bakar batek JSON, Markdown eta HTML aginte-taula sortzen ditu, Git semaforoarekin, auditoriarekin eta klik bakarreko CLI promptarekin.
- **03 · SEGURTASUNA · [3-2-1 sinkronizazioa eta DBEO blindajea](sincronitzacio.md)**: GitHub Pribatua + rclone kanal bikoitza, .gitignore_global, 24/7 nodorako aukerak (Synology/QNAP NASa, Mini-PCa, Raspberry Pi) eta Btrfs/ZFS snapshotak.
- **04 · ERABAKIA · [Autodiagnosi interaktiboa eta Promptak](diagnostic.md)**: 7 galderako testa ezarpen partziala edo osoa erabakitzeko + mahaigaineko edozein agenterentzako neurrira egindako prompt-sortzailea.

## Glosario azkarra irakasleentzat eta profil ez-teknikoentzat

Gidan zehar agertzen diren termino teknikoen definizio argia:

- **Mahaigaineko agentea / CLI**: Zure ordenagailuko karpeten barruan zuzenean lan egiten duen AA laguntzailea (AGY CLI, Claude Code, Codex edo Gemini CLI bezalakoa), ez web txat batean soilik.
- **Git eta biltegia**: Kodearen eta testu-fitxategien aldaketen historia gordetzen duen sistema, ordenagailuen artean sinkronizatzeko eta behar izanez gero atzera egiteko aukera ematen duena.
- **.gitignore_global**: Gitek fitxategi sentikorrak (.env, ikasleen kalkulu-orriak, gakoak) GitHubera inoiz ez igotzea automatikoki eragozten duen arau globalen fitxategia.
- **rclone**: Komando-lerroko tresna librea, fitxategi pribatuak kodearengandik bereizita zure hodeira (Google Drive, Nextcloud, S3) modu selektiboan kopiatzeko.
- **Slug eta projects-map.json**: GitHubek URL baterako erabiltzen duen azenturik eta zuriunerik gabeko izen sinplifikatua; projects-map.json fitxategiak izen hori zure benetako karpetara itzultzen du.
- **24/7 nodoa / NAS**: Egun osoan piztuta dagoen etxeko zerbitzari txiki bat (Synology/QNAP NASa, Mini-PCa edo Raspberry Pi), kopia sinkronizatu bat automatikoki mantentzen duena.
- **Snapshotak (Btrfs / ZFS)**: Diskoaren argazki aldaezinak, ustekabeko ezabatze edo ransomware baten aurrean ordu edo egun batzuk lehenagoko fitxategiak segundotan berreskuratzeko aukera ematen dutenak.
- **OAuth Client ID**: Google Cloud-en sortzen den identifikatzaile propio eta doakoa, rclone zure Google Drive-rekin gako partekatu baten mende egon gabe konekta dadin.
