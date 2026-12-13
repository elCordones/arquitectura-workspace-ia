# Berritasunen eta Bertsioen Erregistroa

> Gida honek eta bere kitak bertsionatze semantikoa (MAJOR.MINOR.PATCH) erabiltzen dute, VERSION.json fitxategian argitaratua, zure agenteak segundo batean egiazta dezan hobekuntzarik dagoen.

### Azken bertsioa duzun egiaztatzeko prompt azkarra

```text
Kontsultatu https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json eta https://elcordones.github.io/arquitectura-workspace-ia/eu/novetats.md. Esan iezadazu zein den argitaratutako azken bertsioa, zer dakarkion nire egungo konfigurazioari eta merezi duen nire scan_projects.py scripta edo nire txantiloiak eguneratzea.
```

## v1.4.0 (2026-12-13) — Segurtasun-gogortzea (berrikuspen teknikoa), Koordinatzaile eleanitza eta rclone crypt zifratzea

- Sinkronizazio-scripten gogortzea (sync-windows.ps1 eta sync-nas.sh): core.excludesfile derrigorrez egiaztatzea commit bakoitzaren aurretik, staging-ean sekretuak blokeatzea, projects-map.json bidezko klonazio automatikoa eta workspace-config Windows-etik igotzea.
- Kanal pribatu blindatua: rclone crypt bezero-aldeko zifratzearen gomendioa eta gida (cloud_crypt:), -Mode purge modua DBEO behin betiko ezabatzeetarako bumerang efekturik gabe, copy --update vs bisync argibidea eta gitignore_global.txt / rclone-filter.txt arteko patroi zehatz eta simetrikoak.
- scan_projects.py v1.4.0 Koordinatzailea (--version eta kit_version JSONean): 5 hizkuntzetako parserra, 2. mailan projects-map.json gabeko abisu faltsuen ezabaketa, Git errore/timeout adierazlea (⚠️ Git?), dokumentatutako azken saioaren ondorengo commiten abisua, Markdown esteka kodetuak (%20) eta 2.000 hitzetik beherako muga bermatua WORKSPACE_DASHBOARD.md fitxategian.
- Dokumentazio-koherentzia eta maketazioa: .callout > strong CSS lerro-jauziaren zuzenketa, kitaren eta SVG blueprintaren bertsio bateratuak, 1. mailan 3 geruzatako 4 fitxategien zehaztapena, Memoria hedatuari buruzko ñabardura zehatza eta Anthropic-en memoria-dokumentaziorako esteka zuzena (Juan José de Haroren berrikuspen teknikotik abiatuta).

## v1.3.0 (2026-12-12) — _privada/PROJECT_STATUS.md eredua, mugikorreko VPN gida eta transkripzioen bilatzailea

- Biltegi publikoetarako euskarria (GitHub Pages) _privada/PROJECT_STATUS.md ereduarekin: kit/scan_projects.py, kit/gitignore_global.txt, kit/rclone-filter.txt, kit/NOTES_INDEX_TEMPLATE.md eta ekoizpeneko 5. ikasgaia 5 hizkuntzetan eguneratuta.
- Koordinatzailea VPN pribatu bidez mugikorretik ikusteko gida, irakurketa hutseko nginx edukiontziarekin (:ro) eta tailscale serve bidez (esposizio publikorik gabe).
- Aukerako kit/search_transcripts.py script berria (Python 3 hutsa, 0 mendekotasun) transcript.jsonl eta transcript_full.jsonl fitxategietan erabaki zaharrak bilatzeko, elkarrizketak testuinguruan kargatu gabe.

## v1.2.0 (2026-12-08) — Maila anitzeko glosarioa (33 termino) eta testuinguruko definizioak in-situ

- «Glosarioa» azpiorri dedikatu berria (glossari.html + glossari.md) 5 hizkuntzetan, korpuseko 33 termino bi geruzatan azalduta: esaldi bakarreko definizio erraza eta arkitekturako xehetasun teknikoa.
- Azentuekiko sentibera ez den berehalako bilatzailea eta iragazki interaktiboak irakurle-mailaren (Oinarrizkoa, Ertaina, Aurreratua) eta gaiaren arabera (IA eta Testuingurua, Memoria, Git/DBEO, 24/7 Hardwarea).
- Estekatze automatiko hibridoa orri bakoitzeko terminoaren lehen agerpenean: azpimarra puntuatu sotila in-situ aurrebista-popoverrarekin (mahaigaina, teklatua eta mugikorra) eta jauzi zuzena glossari.html#terminora.
- Barne-ainguren (#fragment) balidazio automatikoa eta ID kanonikoen paritatea hizkuntzen artean build_site.py-n.
- Goiko menu berria 5 elementutan taldekatua goitibeherako deskribatzaileekin, hizkuntza-hautatzaile trinkoa (🌐), mugikorreko menu bertikala (<dialog>) eta «← Aurrekoa / Hurrengoa →» nabigazio sekuentziala kapitulu bakoitzaren amaieran.

## v1.1.0 (2026-12-07) — Kredituak eta MIAE 2.1 gardentasuna, DBEO iturri lokalak, Telegram aurrebista eta glosarioa

- «Kredituak eta gardentasuna» orri berria (credits.html), osagaikako MIAE 2.1 adierazpenarekin (4. maila arkitektura/koderako eta 5. maila itzulpenetarako), APA aipamenarekin, lizentziekin eta zero jarraipeneko pribatutasun-politikarekin, orri-oina arinduz.
- Telegrameko ChatGPT-IA-edu (t.me/ChatGPTedu) eta Vibe Coding Educativo (t.me/vceduca) irakasle-komunitateetarako aipamen eta esteka esplizituak.
- Plus Jakarta Sans eta JetBrains Mono (WOFF2) tipografien eta CC BY-SA bereizgarriaren ostatatze lokala: zero eskaera Google Fonts-era edo kanpoko CDNetara.
- 5 hizkuntzetan lokalizatutako Open Graph txartelak (1200×630 PNG) Telegramen aurrebista garbia izateko, gai ilunaren kliskadarik gabeko abiaraztea, ARIA teklatu-nabigazioa fitxetan eta 404 orri eleaniztuna.
- Profil ez-teknikoentzako sarrera-ibilbidea (1. maila), 8 terminoko glosario hedagarria eta zifra zein terminologiaren koherentzia-zuzenketa (350/400/2.000w, +50 proiektu, -% 89 metrikaren zehaztasuna eta panel erantzunkorra).

## v1.0.0 (2026-12-07) — Hasierako argitalpen eleaniztuna eta Kit Erreplikagarria

- Argitalpen osoa 5 hizkuntzatan (Katalana, Gaztelania, Galiziera, Euskara eta Ingelesa), agenteentzako Markdown bertsio paraleloarekin (LLMS.md eta orri bakoitzeko .md).
- 3 geruzako memoria mugatuaren zehaztapena (350 / 400 / 2.000 hitz) + galera gabeko HISTORIC_SESSIONS.md artxibo hotza.
- scan_projects.py garbituaren argitalpena (0 mendekotasun), Git semaforoarekin, 14 eguneko jarduerarekin, 2.000 hitzeko mugaren auditoriarekin, extra-projects.json euskarriarekin eta CLI promptaren botoiarekin.
- Koordinatzailearen zuzeneko demo interaktiboa fikziozko 10 proiekturekin eta 7 galderako Autodiagnosi Galdetegia neurrira egindako prompt-sortzailearekin.
- Hardware anitzeko dokumentazioa 24/7 nodorako (Synology/QNAP/TrueNAS NASa, Linux Mini-PCa, Raspberry Pi edo zerbitzaririk gabeko modua) eta MIAE 2.1 adierazpen gardena.

