# IA Workspace Arkitekturaren Glosarioa

> Korpuseko kontzeptu bakoitza bi geruzatan azaltzen da: esaldi bakarreko definizio erraza (jergarik gabe) eta arkitektura honetan duen zeregin zehatza. Irakurle-mailaren edo gaiaren arabera bilatu eta iragaz dezakezu.

## IA, Promptak eta Testuingurua

### Mahaigaineko / CLI agentea (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Zure ordenagailuko karpeten barruan zuzenean lan egiten duen IA laguntzailea (terminaletik edo editore batetik), ez web-txat batean bakarrik.
- **Arkitektura honetan**: AGY CLI, Claude Code, Codex edo Gemini CLI bezalako tresnek fitxategi lokalak irakurri, kodea editatu eta scriptak exekutatzen dituzte. Arkitektura honek karpetak antolatzen ditu edozeinek testuingurua segundotan berreskura dezan.
- **Lotutako zutabea:** [Ikuspegi orokorra](index.md)

### Testuinguru-leihoa eta tokenak (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: IA eredu batek elkarrizketa bakoitzean duen «lan-memoria» mugatua, token izeneko testu-zatietan neurtua.
- **Arkitektura honetan**: Egoera-fitxategi luzeegiak kargatzen badituzu, leihoa zaratarekin betetzen da, kostua handitzen da eta agenteak zehaztasuna galtzen du. Horregatik 3 geruza aktiboek hitz-muga zorrotzak dituzte.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Prompta (agindu egituratua) (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: IA agenteari zer egin behar duen, zer mugarekin eta zein emaitza espero duzun azaltzeko idatzitako eskaera.
- **Arkitektura honetan**: Gidan klik bakarrean kopiatzeko promptak aurkituko dituzu zure ekipoa irakurketa-moduan auditatzeko, fitxategiak trinkotzeko edo bertsioak egiaztatzeko. Gainera, Koordinatzaileak proiektu bakoitzaren CLI prompta sortzen du.
- **Lotutako zutabea:** [Autodiagnosia eta Promptak](diagnostic.md)

### Markdown (.md) (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Testu arrunteko formatu oso arina, sinbolo errazak (# izenburuak, - zerrendak, [ ] zereginak) erabiltzen dituena eta pertsonek zein IA agenteek erraz irakurtzen dutena.
- **Arkitektura honetan**: Arkitekturako memoria bizi guztia (GEMINI.md, PROFILE.md, PROJECT_STATUS.md eta HISTORIC_SESSIONS.md) Markdown formatuan gordetzen da, programa jabedunen mende egon gabe.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### MIAE 2.1 Esparrua (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Juan José de Harok sortutako hezkuntza-estandarra, lan batean IAk izandako parte-hartze maila gardentasunez deklaratzeko.
- **Arkitektura honetan**: Etiketa orokor baten ordez, gida honek osagaika deklaratzen du MIAE 2.1 maila: 4. maila (Kosorkuntza) arkitektura, kode eta katalanezko bertsioan, eta 5. maila (Giza gainbegiratzea) itzulpen automatikoetan.
- **Lotutako zutabea:** [Kredituak eta gardentasuna](credits.md)

### Tresnarekiko agnostikoa (🔵 Ertaina)
- **Esaldi bakarrean**: Edozein programa edo hornitzailerekin berdin funtzionatzeko diseinatua, plataforma bakar bati lotu gabe.
- **Arkitektura honetan**: Arkitektura testu-fitxategietan (.md, .json), Git-en eta Python 3 estandarrean oinarritzen denez, AGY CLI, Claude Code, Codex edo Gemini CLI artean alda dezakezu oharrik galdu gabe.
- **Lotutako zutabea:** [Ikuspegi orokorra](index.md)

### LLMS.md (agenteentzako aurkibidea) (🔵 Ertaina)
- **Esaldi bakarrean**: Webgune baten erroan jarritako testu arrunteko laburpen-fitxategia, IA agente batek egitura begirada batean uler dezan.
- **Arkitektura honetan**: Auditoria- edo ezarpen-prompt bat itsasten duzunean, agenteak LLMS.md irakurtzen du lehenik eta orri bakoitzaren .md bertsiora zuzenean jotzen du, HTML bisuala aztertzen tokenik alferrik galdu gabe.
- **Lotutako zutabea:** [Ikuspegi orokorra](index.md)

### MCP (Model Context Protocol) (🟠 Aurreratua)
- **Esaldi bakarrean**: IA agente bat kanpoko tresnekin, datu-baseekin edo zerbitzu lokalekin modu seguruan konektatzeko protokolo irekia.
- **Arkitektura honetan**: MCP konfigurazio-fitxategiek (mcp_config.json kasu) sarritan tokenak edo bide pribatuak gordetzen dituzte; horregatik, Git-en blokeatzen dira .gitignore_global bidez eta rclone kanal pribatutik bakarrik sinkronizatzen dira.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

## Memoria Mugatua eta Koordinatzailea

### Workspace (lan-eremua) (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Zure ordenagailuko karpeta nagusia, non proiektu, ohar eta script guztiak modu ordenatuan bizi diren.
- **Arkitektura honetan**: Arkitektura honetan workspacea ekosistema bateratua da: konfigurazio-karpeta nagusia (workspace-config/), aurrizkidun proiektuak eta Koordinatzaileak sortutako aurkibideak biltzen ditu.
- **Lotutako zutabea:** [Koordinatzailea](coordinador.md)

### Memoria mugatua (hitz-sabaia) (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Agenteak saioa hastean irakurtzen dituen fitxategiei gehieneko tamaina-muga jartzea, azkarra eta zehatza izaten jarrai dezan.
- **Arkitektura honetan**: 3 geruza aktibotan antolatzen da: arau finkoak (~350 hitz), profil eta ohar partekatuak (<= 400 hitz) eta PROJECT_STATUS.md egoera bizia (<= 2.000 hitz), scan_projects.py-k automatikoki auditatua.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Checkpoint (kontrol-puntua) (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Saio bakoitzaren amaieran idatzitako paragrafo laburra, lana non geratu den eta hurrengo urratsa zein den zehatz azaltzen duena.
- **Arkitektura honetan**: Koordinatzaileak PROJECT_STATUS.md bakoitzeko Checkpointa automatikoki erauzten du HTML panelean erakusteko eta CLI promptean txertatzeko, testuingurua behin eta berriz ez azaltzeko.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Artxibo hotza (HISTORIC_SESSIONS.md) (🔵 Ertaina)
- **Esaldi bakarrean**: Saio zaharren aktak gordetzen diren fitxategi historikoa, ezer ez galtzeko baina agenteak eskatzen diozunean bakarrik kontsultatzeko.
- **Arkitektura honetan**: Egoera bizia (PROJECT_STATUS.md) eta artxibo hotza (HISTORIC_SESSIONS.md) bereizteak 0 token gastatzea bermatzen du saioa hastean, proiektuaren trazabilitate osoa mantenduz.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Lossless errotazioa (galerarik gabekoa) (🔵 Ertaina)
- **Esaldi bakarrean**: Fitxategi aktibo bateko informazio zaharra artxibo historikora eramatea, datu garrantzitsurik ezabatu edo laburtu gabe.
- **Arkitektura honetan**: PROJECT_STATUS.md batek 2.000 hitz gainditzen dituenean, lossless errotazioak aurreko aktak eta [x] zereginak HISTORIC_SESSIONS.md-ra mugitzen ditu. Kasu errealean 16.000 hitzetik 1.705era jaitsi zen (-%89).
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Mantentze determinista (🔵 Ertaina)
- **Esaldi bakarrean**: Arau finkoetan eta kode aurreikusgarrian oinarritutako prozesua, beti emaitza bera ematen duena IAren inprobisaziorik eta token-gasturik gabe.
- **Arkitektura honetan**: Gaueko «amets-agente» batek ez bezala, scan_projects.py-k modu deterministan auditatzen ditu hitzak, Git egoera eta zereginak ~10 segundotan, zero kostuan eta giza kontrolpean.
- **Lotutako zutabea:** [Memoria mugatua](memoria.md)

### Aurrizki bidezko taxonomia laua (🔵 Ertaina)
- **Esaldi bakarrean**: Proiektu-karpeta guztiak maila bakarrean jartzea, izenaren hasieran arloa adierazten duen aurrizki batekin (EDU -, JOC -, NAS - edo PERS -).
- **Arkitektura honetan**: Windows-en bideak luzatzen dituzten azpikarpeta sakonak saihesten ditu, ordena alfabetiko naturala mantentzen du eta Koordinatzaileari proiektu bakoitza automatikoki sailkatzen uzten dio.
- **Lotutako zutabea:** [Koordinatzailea](coordinador.md)

### JSON (WORKSPACE_INDEX.json) (🔵 Ertaina)
- **Esaldi bakarrean**: Gako-balio bikoteetan egituratutako datu-formatu estandarra, edozein script edo tresna informatikok erraz irakurtzen duena.
- **Arkitektura honetan**: Koordinatzaileak WORKSPACE_INDEX.json sortzen du proiektu guztien metrikekin, eta extra-projects.json (Git-etik kanpoko karpeta lokalak) edo projects-map.json bezalako fitxategiak irakurtzen ditu.
- **Lotutako zutabea:** [Koordinatzailea](coordinador.md)

## Git, Kanal Bikoitza eta RGPD Pribatutasuna

### Git eta biltegia (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Kodearen eta testu-fitxategien aldaketa-historia osoa gordetzen duen bertsio-kontrol sistema, ordenagailuen artean sinkronizatzeko eta atzera egiteko.
- **Arkitektura honetan**: A Kanala osatzen du (kodea, profila, oharrak eta skillak GitHub Pribatura). Ikasleen datuak eta sekretuak ez dira inoiz igotzen, eta ez da inoiz hodei-bezero generikorik jarri behar .git karpeten gainean.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Commit (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Git barruan gordetako «argazki» bat, aldaketa-multzo zehatz bat datarekin eta azalpen-mezu batekin erregistratzen duena.
- **Arkitektura honetan**: Koordinatzaileak proiektu bakoitzaren azken 14 egunetako commitak aztertzen ditu Jarduera fitxa elikatzeko eta Git semaforoa (gorde gabeko edo igo gabeko aldaketak) erakusteko.
- **Lotutako zutabea:** [Koordinatzailea](coordinador.md)

### .env fitxategia eta API gakoak (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Pasahitzak, tokenak eta sarbide-gako pribatuak gordetzeko ezkutuko testu-fitxategiak, iturburu-kodearen barruan idatzita gera ez daitezen.
- **Arkitektura honetan**: .env fitxategi bat akatsez GitHubera igotzen bada, gakoak historian agerian geratzen dira. Arkitekturak Git-etik globalki baztertzen ditu eta rclone kanal pribatutik bakarrik erreplikatzen ditu.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### RGPD eta datu-suhesia (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Europako Datuak Babesteko Erregelamendu Orokorra eta ikasleen edo pertsonen datuak baimendutako inguruneetatik ateratzea eragozten duten hesi teknikoak.
- **Arkitektura honetan**: RGPD suhesiak fisikoki bereizten ditu kodea (Git) eta ikasleen kalkulu-orriak (.xlsx, .csv, .db) zein sekretuak (.env), jatorrian .gitignore_global bidez blokeatuz. Webgune honek ere ez du cookierik edo hirugarrenen eskaerarik.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### .gitignore_global (core.excludesfile) (🔵 Ertaina)
- **Esaldi bakarrean**: Arau-zerrenda globala, Git-i ordenagailuko edozein proiektutan fitxategi sentikorrak jarraitzea edo igotzea automatikoki debekatzen diona.
- **Arkitektura honetan**: Sisteman core.excludesfile behin konfiguratuta, biltegi berri bateko ahanztura batek ezin du inoiz .env, .xlsx, .csv, .db edo mcp_config.json fitxategirik GitHubera igo.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### 3-2-1 segurtasun-kopien araua (🔵 Ertaina)
- **Esaldi bakarrean**: Segurtasun-kopietako praktika on unibertsala: datuen 3 kopia izatea, 2 euskarri desberdinetan, eta gutxienez kopia 1 etxetik kanpo.
- **Arkitektura honetan**: Hemen ordenagailuetako diskoak (mahaigainekoa eta eramangarria), RAID/snapshotak dituen 24/7 etxeko nodoa eta etxetik kanpoko hodeiko kopia bertsionatuak (GitHub Pribatua + rclone) uztartuz betetzen da.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### rclone (🔵 Ertaina)
- **Esaldi bakarrean**: Komando-lerroko tresna libre eta arina, fitxategiak hautatuta zure hodei pribatura (Google Drive, Nextcloud, WebDAV edo S3) kopiatzen dituena.
- **Arkitektura honetan**: Arkitekturako B Kanala osatzen du: rclone-filter.txt bidez fitxategi pribatu edo sentikorrak (.env, .xlsx, .csv) bakarrik sinkronizatzen ditu ~0,3 segundotan, .git eta node_modules alde batera utziz.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Slug eta projects-map.json (🔵 Ertaina)
- **Esaldi bakarrean**: Sluga azenturik eta zuriunerik gabeko izen sinplifikatua da web-helbideetarako; JSON mapak slug bakoitza benetako karpeta-izenera itzultzen du.
- **Arkitektura honetan**: GitHubek biltegi-izenetan azenturik eta zuriunerik onartzen ez duenez, projects-map.json-ek karpeta-izen irakurgarriak berdin mantentzen ditu ekipo guztietan.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Bumerang efektua (🔵 Ertaina)
- **Esaldi bakarrean**: Karpeta bat lokalean ezabatzen duzunean, sinkronizazio automatikoak zerbitzaritik berriro deskargatzea aktibo gisa agertzen jarraitzen duelako.
- **Arkitektura honetan**: Arkitektura honetan proiektu bat diskotik ezabatzean gertatzen da projects-map.json-etik kendu aurretik: scriptak falta dela ikusi eta GitHubetik berriro klonatzen du.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

## 24/7 Nodoa, Edukiontziak eta Sarea

### 24/7 Nodoa eta etxeko NASa (🟢 Oinarrizkoa)
- **Esaldi bakarrean**: Egun osoan piztuta dagoen etxeko zerbitzari edo biltegiratze-ekipo txikia (NAS), zuk esku hartu gabe kopia automatikoak egiten dituena.
- **Arkitektura honetan**: Aukerako 4. mailako pieza da. 15 minuturo sync-nas.sh exekutatzen du biltegi guztien eta rclone kanalaren kopia lokala mantentzeko; Synology/QNAP NAS bat, Mini-PC bat edo Raspberry Pi bat izan daiteke.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Mini-PC eta Raspberry Pi (🔵 Ertaina)
- **Esaldi bakarrean**: Kontsumo elektriko oso txikiko ordenagailu trinkoak, 24/7 etxeko zerbitzari gisa jardun dezaketenak NAS tradizional bat baino askoz kostu txikiagoan.
- **Arkitektura honetan**: Edozein Intel N100 Mini-PCk edo USB/NVMe SSDa duen Raspberry Pi 4/5 batek Linux, Git, rclone eta Python 3 exekutatzen ditu 3–12 W-rekin, 15 minuturo +50 proiektu gobernatzeko nahikoa.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Bertsio semantikoa (SemVer eta VERSION.json) (🔵 Ertaina)
- **Esaldi bakarrean**: Hiru zifrako bertsio-zenbaketa (MAJOR.MINOR.PATCH, adib. 1.2.0), aldaketa batek akatsak zuzentzen, funtzioak gehitzen edo bateragarritasuna hausten duen berehala adierazten duena.
- **Arkitektura honetan**: Gida honek uneko bertsioa VERSION.json-en argitaratzen du, zure agenteak instalazio lokala azken bertsioarekin alderatu eta zure oharrak gainidatzi gabe eguneratze seguruak proposa ditzan.
- **Lotutako zutabea:** [Berrikuntzak](novetats.md)

### OAuth Client ID propioa (🟠 Aurreratua)
- **Esaldi bakarrean**: Zure Google Cloud kontuan sortutako doako kredentziala, rclone zure Google Drivera zuzenean konekta dadin gako partekatu baten mende egon gabe.
- **Arkitektura honetan**: Google Driverako rclone-ren client_id partekatua 2026an erretiratzen da. OAuth aplikazio propioa (Ekoizpen moduan) sortzeak edo Nextcloud/WebDAV/S3 erabiltzeak egonkortasuna eta kontrol osoa bermatzen ditu.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### RAID (diskoen erredundantzia) (🟠 Aurreratua)
- **Esaldi bakarrean**: Zerbitzari batean bi disko gogor edo gehiago konbinatzen dituen sistema, disko bat fisikoki hondatzen bada datuak bestean osorik mantentzeko.
- **Arkitektura honetan**: RAIDak 24/7 nodoko hardware-matxuretatik babesten du, baina ez ditu kanpoko kopiak (offsite) edo snapshotak ordezkatzen, nahi gabeko ezabaketa bat berehala erreplikatzen delako disko guztietan.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Snapshot aldaezinak (Btrfs / ZFS) (🟠 Aurreratua)
- **Esaldi bakarrean**: Diskoaren irakurketa soileko unean uneko irudiak, denboran atzera egin eta ordu edo egun batzuk lehenagoko fitxategiak segundotan berreskuratzeko.
- **Arkitektura honetan**: Btrfs eta ZFS fitxategi-sistemek snapshotak sortzen dituzte disko-espazio osoa bikoiztu gabe. Nahi gabeko ezabaketen edo ransomware erasoen aurkako defentsa nagusia dira 24/7 etxeko nodoan.
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### Docker eta edukiontzia (🟠 Aurreratua)
- **Esaldi bakarrean**: Zerbitzu bat edozein Linux zerbitzaritan berdin funtzionatzeko behar duen guztiarekin paketatzen duen software-«kutxa isolatua».
- **Arkitektura honetan**: 4. mailan 24/7 nodoko sinkronizazio-prozesu automatikoak modu garbi eta errepikagarrian exekutatzeko erabiltzen da (eta, bide-orrian, Koordinatzailearen irakurketa soileko nginx bisore bat).
- **Lotutako zutabea:** [3-2-1 Backup eta RGPD](sincronitzacio.md)

### VPN pribatua (Tailscale) (🟠 Aurreratua)
- **Esaldi bakarrean**: Zure mugikorra eta ordenagailuak etxeko zerbitzariarekin sare lokal berean baleude bezala lotzen dituen tunel zifratu pribatua, Internetera porturik ireki gabe.
- **Arkitektura honetan**: Etxetik kanpo zaudenean WORKSPACE_DASHBOARD.html mugikorretik modu seguruan kontsultatzeko aukera ematen du, workspaceko daturik sare publikora inoiz atera gabe.
- **Lotutako zutabea:** [Bilakaera eta heldutasuna](maduresa.md)

