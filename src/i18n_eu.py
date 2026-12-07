"""Eduki osoak euskaraz (build_site.py-rako eskema kanonikoa)."""

DATA = {
    "lang": "eu",
    "lang_name": "Euskara",
    "miae_url": "https://jjdeharo.github.io/miae/eu/",
    "ui": {
        "site_title": "AA Lan-eremuaren Arkitektura",
        "site_tagline": "Memoria mugatua, koordinatzaile determinista eta 3-2-1 DBEO babeskopia mahaigaineko agenteentzat",
        "skip_link": "Joan eduki nagusira",
        "theme_dark": "Iluna",
        "theme_light": "Argia",
        "copy": "Kopiatu",
        "copied": "Kopiatuta!",
        "md_link": "Orri hau Markdown formatuan",
        "llms_link": "Agenteentzako aurkibidea (LLMS.md)",
        "kit_link": "Deskargatu Kita (.zip)",
        "ver_link": "VERSION.json (v1.0.0)",
        "footer_lic": "Kodearen lizentzia: AGPL v3 · Edukia: CC BY-SA 4.0",
        "footer_miae": "AArekin landua · MIAE 2.1eko 4. maila (Kosorkuntza)",
        "footer_credits": "Juan José de Haroren «Memoria hedatua» ekosisteman eta MIAE esparruan inspiratua, eta irakasle-komunitatearekin kontrastatua.",
        "nav": {
            "index": "Ikuspegi orokorra",
            "memoria": "Memoria mugatua",
            "coordinador": "Koordinatzailea",
            "sincronitzacio": "3-2-1 Babeskopia eta DBEO",
            "diagnostic": "Autodiagnosia eta Promptak",
            "maduresa": "Heldutasuna eta MIAE",
            "novetats": "Berritasunak v1.0",
        },
        "demo_title": "Koordinatzailearen Demo Interaktiboa",
        "demo_banner": "% 100 fikziozko datuak iragazkiak, fitxak, 2.000 hitzeko auditoria eta CLI promptaren kopia probatzeko.",
        "demo_back": "Itzuli Koordinatzailera",
        "demo_intro": "Egin klik edozein txartelean, aldatu fitxaz edo iragazi egoeraren arabera, scan_projects.py scriptak sortutako HTML fitxategi estatiko bakar batek 50 proiektu baino gehiago nola gobernatzen dituen ikusteko.",
        "demo_tab_projects": "📁 Proiektuak (10)",
        "demo_tab_tasks": "✅ Egiteke dauden atazak (21)",
        "demo_tab_activity": "🕒 14 eguneko jarduera (7)",
        "demo_tab_health": "🩺 Auditoria (2)",
        "demo_search_ph": "Bilatu proiektua, egoera edo ataza...",
        "demo_f_all": "Egoera: Guztiak",
        "demo_f_recent": "Berriak (<=14e)",
        "demo_f_dirty": "Git aldaketekin",
        "demo_f_over": "2.000 hitzetik gora",
        "demo_m_proj": "Indexatutako proiektuak",
        "demo_m_tasks": "Egiteke dauden atazak [ ]",
        "demo_copy_prompt": "Kopiatu CLI prompta",
    },
    "svgs": {
        "hero_title": "AA Lan-eremuaren Arkitekturaren 3 zutabeen planoa",
        "hero_desc": "3 geruzako memoria mugatuaren eskema, scan_projects.py koordinatzaile determinista eta 3-2-1 sinkronizazio hibridoa DBEO blindajearekin.",
        "p1_head": "MEMORIA MUGATUA",
        "p1_l1": "Arau finkoak (GEMINI/AGENTS)",
        "always": "beti irakurria",
        "p1_l2": "PROFILE.md + notes/INDEX.md",
        "shared": "partekatua",
        "per_proj": "proiektu aktiboa soilik",
        "on_demand": "artxibo hotza · eskatutakoan",
        "p2_head": "KOORDINATZAILEA",
        "p2_sub": "Python 3 hutsa · 0 mendekotasun",
        "p2_out_title": "Gobernantza determinista",
        "p2_f1": "Git semaforoa eta 14e jarduera",
        "p2_f2": "<= 2.000w muga-auditoria",
        "p2_f3": "CLI prompta klik bakarrean",
        "p3_head": "3-2-1 BABESKOPIA DBEO",
        "p3_git": "Kodea, skillak, profila eta oharrak",
        "p3_rclone": ".env, MCP eta ikasleen datuak (.xlsx/.csv)",
        "p3_nas": "NAS / Mini-PC / RPi 15 min-ro",
        "hero_footer": "MAHAIGAINEKOA  <--->  ERAMANGARRIA (klik 1)  <--->  24/7 NODOA (NAS / Mini-PC / RPi)  <--->  MUGIKORRA (VPN)",
        "mem_title": "Testuinguruaren pilaketa-kurba vs 2.000 hitzeko muga",
        "mem_desc": "16.000 hitzerainoko hazkunde mugagabearen eta 1.705 hitzera egindako galera gabeko errotazioaren arteko alderaketa.",
        "mem_chart_head": "KASU ERREAL ANONIMIZATUA · HAZKUNDEA VS ERROTAZIOA",
        "mem_xaxis": "Pilatutako lan-saioak (33 saio)",
        "mem_legend": "Terrakota: mugarik gabe | Berdea: HISTORIC_SESSIONS.md-ra",
        "mem_stack_head": "3 GERUZA AKTIBOAK + ARTXIBO HOTZA",
        "mem_l1": "Laneko arau aldaezinak",
        "mem_l2": "Profila eta proiektu arteko erabakiak",
        "mem_l3": "Egoera bizia + Kontrol-puntua + [ ]",
        "mem_cold": "Akta zaharrak · 0 token abiaraztean",
        "coord_title": "scan_projects.py scriptaren indexazio hirukoitzeko pipelinea",
        "coord_desc": "Aurrizkidun karpetak eta proiektu lokalak JSON, Markdown eta HTMLra indexatuta.",
        "c_in_head": "TAXONOMIA LAUA (+50 PROI.)",
        "c_extra": "Gitetik kanpoko proiektu lokalak",
        "c_eng_1": "Markdown analizatzaile malgua",
        "c_eng_2": "Git egoera + 14 eguneko commitak",
        "c_eng_3": "Hitz-kontaketa (<=2k)",
        "c_eng_4": "Osasun- eta lehentasun-auditoria",
        "c_out_json": "Tresna eta AArako aurkibide egituratua",
        "c_out_md": "Kontsultetarako mapa global arina",
        "c_out_html": "Aginte-taula interaktibo autonomoa",
        "sync_title": "Kanal bikoitzeko 3-2-1 topologia hibridoa eta DBEO suebakia",
        "sync_desc": "Git kanalaren eta rclone kanalaren bereizketa fisikoa 24/7 etxeko nodoarekin.",
        "s_pc": "MAHAIGAINEKOA",
        "s_pc_sub": "CLI / IDE agentea · lan trinkoa",
        "s_laptop": "ERAMANGARRIA",
        "s_laptop_sub": "Mugikortasuna / gela · lan-eremu bera",
        "s_node": "24/7 NODOA (AUKERAKOA)",
        "s_node_sub": "Synology/QNAP NAS · Mini-PC · RPi",
        "s_fw_head": "DBEO SUEBAKIA",
        "s_never_git": "INOIZ EZ GITHUBERA",
        "s_gh_1": "Biltegi pribatuak + publikoak (Pages)",
        "s_gh_2": "Zuriune/azentuak mantentzen ditu (projects-map)",
        "s_gh_3": "Profila, oharrak eta skillak sinkronizatzen ditu",
        "s_rc_1": "Sekretuak eta fitxategi pertsonal/eskolarrak",
        "s_rc_2": "Iragazitako fitxategiak soilik mugitzen ditu (~0,3 s)",
        "s_rc_3": ".git eta node_modules baztertzen ditu",
    },
    "diag": {
        "title": "Autodiagnosi galdetegia (7 galdera)",
        "intro": "Erantzun zure egungo antolaketaren arabera. Kalkulua % 100 zure nabigatzailean egiten da (ez da daturik bidaltzen) eta gomendio modular zintzo bat + zure agenterako prompt pertsonalizatu bat sortzen ditu.",
        "submit": "Kalkulatu balorazioa eta sortu prompta",
        "adopt_heading": "Zer komeni zaizu orain ezartzea",
        "skip_heading": "Zer EZ duzu behar oraindik (saihestu gehiegizko ingeniaritza)",
        "prompt_heading": "Zure agenterako neurrira sortutako prompta",
        "questions": [
            {
                "name": "q_projects",
                "legend": "1. Zenbat proiektu edo karpeta aktibo mantentzen dituzu normalean?",
                "options": [
                    ("small", "1 eta 5 proiektu artean"),
                    ("medium", "6 eta 15 proiektu artean"),
                    ("large", "15 proiektu baino gehiago (ekosistema handia)"),
                ],
            },
            {
                "name": "q_devices",
                "legend": "2. Zenbat ekipotatik egiten duzu lan AA agenteekin?",
                "options": [
                    ("single", "Ordenagailu bakar batetik"),
                    ("two", "2 ekipotatik (adib. mahaigainekoa + eramangarria)"),
                    ("nas", "Hainbat ekipotatik eta 24/7 babeskopia automatikoa nahi dut"),
                ],
            },
            {
                "name": "q_privacy",
                "legend": "3. Nolako datu sentikorrak daude zure karpetetan?",
                "options": [
                    ("public", "Kodea edo datu pribaturik gabeko testuak soilik"),
                    ("secrets", "API gakoak, .env fitxategiak edo MCP konfigurazioak"),
                    ("rgpd", "Datu pertsonalak edo ikasleenak (DBEO/RGPD: .xlsx, .csv, .db)"),
                ],
            },
            {
                "name": "q_agent",
                "legend": "4. Zein AA tresna erabiltzen duzu batez ere?",
                "options": [
                    ("cli", "Terminaleko agentea (AGY CLI, Claude Code, Codex, Gemini CLI)"),
                    ("ide", "AA editorea (Cursor, Windsurf, VS Code + agentea)"),
                    ("web", "Batez ere web txata (baina agente lokalera pasa nahi dut)"),
                ],
            },
            {
                "name": "q_memory",
                "legend": "5. Nola kudeatzen duzu gaur egun saioen arteko memoria?",
                "options": [
                    ("zero", "Hutsetik hasten naiz edo testuingurua berriro azaltzen dut aldi oro"),
                    ("single_file", "Jarraibide-fitxategi global bat dut, baina proiektuko ordenarik gabe"),
                    ("bloated", "Baditut egoera-dokumentuak, baina mugarik gabe hazten eta puzten dira"),
                ],
            },
            {
                "name": "q_pain",
                "legend": "6. Zein da zure traba nagusia une honetan?",
                "options": [
                    ("context", "Aste batetik bestera proiektu baten haria galtzea"),
                    ("governance", "Begirada batean ez jakitea zer dudan egiteke edo Giten aldatuta"),
                    ("sync", "Ekipoak desinkronizatzeko edo GitHubera datu pribatuak isurtzeko beldurra"),
                ],
            },
            {
                "name": "q_server",
                "legend": "7. Baduzu 24/7 piztuta dagoen hardwarerik babeskopia automatikoetarako?",
                "options": [
                    ("none", "Ez dut aparteko zerbitzaririk (PC/eramangarria eta hodeia soilik)"),
                    ("sbc", "Linux Mini-PC bat edo Raspberry Pi bat SSDarekin"),
                    ("nas", "Etxeko NAS bat (Synology, QNAP, TrueNAS edo antzekoa)"),
                ],
            },
        ],
        "js_i18n": {
            "kitUrl": "https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip",
            "llmsUrl": "https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md",
            "agentLabels": {
                "cli": "terminaleko agentea (AGY CLI / Claude Code / Codex / Gemini CLI)",
                "ide": "mahaigaineko AA editorea",
                "web": "mahaigaineko agentearen ingurune lokal berria",
            },
            "serverLabels": {
                "none": "24/7 zerbitzaririk gabe (eskaeraren araberako sinkronizazioa soilik)",
                "sbc": "24/7 nodoa Linux Mini-PC edo Raspberry Pi batean",
                "nas": "24/7 etxeko NASa (Synology/QNAP/TrueNAS, Docker eta snapshotekin)",
            },
            "privacyLabels": {
                "public": "datu sentikorrik gabeko kodea",
                "secrets": "API gakoak / .env / MCPak",
                "rgpd": "DBEO/RGPD araudiaren menpeko datu sentikor edo eskolarrak (.xlsx/.csv/.db)",
            },
            "levels": {
                "1": {
                    "badge": "1. MAILA · EZARPEN PARTZIAL ARINA",
                    "title": "3 Geruzako Memoria Mugatua (Aparteko azpiegiturarik gabe)",
                    "summary": "Ekipo bakar batean proiektu gutxirekin, hobekuntzarik handiena memoria 3 geruzatan ordenatzeak dakar, 400 / 2.000 hitzeko mugarekin. Berehalako jarraipena ematen dizu script konplexurik gehitu gabe.",
                    "adopt": [
                        "Jarraibide finkoen fitxategia (GEMINI.md / CLAUDE.md / AGENTS.md) hitz-mugaren arauarekin.",
                        "PROFILE.md + notes/INDEX.md (<= 400 hitz) proiektu guztien artean partekatuta.",
                        "PROJECT_STATUS.md (<= 2.000 hitz) eta HISTORIC_SESSIONS.md artxiboa eskaeraren arabera.",
                    ],
                    "skip": [
                        "Ekipo anitzeko sinkronizazio-scriptak eta 24/7 NAS zerbitzaria.",
                        "Biltegien mapa konplexua makina bakar batean lan egiten duzun bitartean.",
                    ],
                },
                "2": {
                    "badge": "2. MAILA · GOBERNANTZAKO EZARPEN PARTZIALA",
                    "title": "Memoria Mugatua + Lan-eremuaren Koordinatzailea (scan_projects.py)",
                    "summary": "Proiektuen edo historikoaren bolumenak ikuspegi globala eskatzen du dagoeneko. Koordinatzaileak HTML aginte-taula, egiteke dauden [ ] atazen zerrenda globala, Git semaforoa eta fitxategi batek 2.000 hitz gainditzean abisu automatikoa ematen dizkizu.",
                    "adopt": [
                        "1. mailako pieza guztiak (3 geruza mugatuak eta ohar partekatuak).",
                        "Aurrizki bidezko taxonomia laua (EDU -, JOC -, PERS -...) eta scan_projects.py.",
                        "Galdera globaletarako WORKSPACE_DASHBOARD.md kontsultatzea eta CLI promptaren botoia.",
                    ],
                    "skip": [
                        "24/7 Docker edukiontzia, zaintzarik gabeko babeskopiarik edo ekipo anitzeko sarbide jarraiturik behar ez duzun bitartean.",
                    ],
                },
                "3": {
                    "badge": "3. MAILA · EKIPO ANITZEKO ETA DBEO EZARPEN AURRERATUA",
                    "title": "Memoria + Koordinatzailea + Kanal Bikoitz Segurua (GitHub Pribatua + rclone)",
                    "summary": "Ekipo bat baino gehiagotan lan egiteak edo datu sentikorrak/DBEO tratatzeak lehen unetik kodea eta datu pribatuak fisikoki bereiztea eskatzen du, klik bakarreko sinkronizazio fidagarria mantenduz.",
                    "adopt": [
                        "1. eta 2. mailako pieza guztiak (memoria mugatua + Koordinatzailea).",
                        ".gitignore_global bidezko blindaje global derrigorrezkoa, biltegirik igo aurretik.",
                        "Kanal bikoitza: GitHub Pribatua projects-map.json fitxategiarekin + rclone (OAuth propioarekin) hodei pribatura.",
                        "Klik bakarreko sinkronizazio-scripta (sync-windows.ps1 edo baliokidea) ekipoz aldatzean.",
                    ],
                    "skip": [
                        "24/7 NAS edo Mini-PC bat zabaltzea, eskuzko klik bakarreko sinkronizazioak egunerokoa ondo estaltzen badizu.",
                    ],
                },
                "4": {
                    "badge": "4. MAILA · EZARPEN OSOA (3-2-1 EKOSISTEMA)",
                    "title": "Arkitektura Osoa 24/7 Etxeko Nodoarekin eta Snapshotekin",
                    "summary": "Zure konfigurazioa ezin hobeto egokitzen da ekoizpeneko arkitektura osoarekin: memoria mugatua, gobernantza bisuala, DBEO kanal bikoitza eta 24/7 nodo bat (NAS, Mini-PC edo Raspberry Pi) snapshot aldaezinekin.",
                    "adopt": [
                        "1., 2. eta 3. mailako pieza guztiak.",
                        "24/7 nodoa (Synology/QNAP/TrueNAS NASa, Linux Mini-PCa edo Raspberry Pi) sync-nas.sh scriptarekin 15 minuturo.",
                        "Btrfs edo ZFS snapshotak, ustekabeko ezabatzeen eta ransomwarearen aurkako defentsa gisa.",
                        "Etxeko/tokiko proiektu sentikorrak Koordinatzaileari lotuta extra-projects.json bidez (Gitetik kanpo).",
                    ],
                    "skip": [
                        "Ez dago oharrak berridazten tokenak gastatzen dituzten gaueko agenterik muntatu beharrik: scan_projects.py scriptaren auditoria deterministak zero kostuan betetzen du kalitate-kontrola.",
                    ],
                },
            },
            "promptTemplate": (
                "AA Lan-eremuaren Arkitekturaren {LEVEL_NUM}. MAILA ({LEVEL_TITLE}) ebaluatu eta nire ingurunean ezarri nahi dut.\n"
                "Testuingurua: tresna hau darabilt: {AGENT}; datu hauek kudeatzen ditut: {PRIVACY}; eta nire zerbitzari-egoera hau da: {SERVER}.\n\n"
                "Derrigorrezko urratsak:\n"
                "1. Irakurri lehenik {LLMS_URL} aurkibide publikoa eta deskargatu kit garbia {KIT_URL} helbidetik.\n"
                "2. Irakurri INSTALACIO_IA.md osorik eta auditatu nire egungo lan-eremua IRAKURKETA HUTSEKO MODUAN (ezer ezabatu edo gainidatzi gabe).\n"
                "3. Erakutsi laburpen motz bat honekin: zenbat proiektu ditudan, egoera-dokumenturen batek 2.000 hitz gainditzen dituen, Gitera fitxategi sentikorrak isurtzeko arriskurik dagoen eta {LEVEL_NUM}. mailarako plan zehatza.\n"
                "4. Itxaron nire baieztapena edozein aldaketa aplikatu aurretik, eta galdetu ondorioztatu ezin ditzakezun datuak soilik."
            ),
        },
    },
    "pages": {
        "index": {
            "meta_title": "AA Lan-eremuaren Arkitektura — Memoria, Koordinatzailea eta 3-2-1 Babeskopia",
            "meta_desc": "Gida teknikoa eta kit erreplikagarria mahaigaineko AA agenteekin dozenaka proiektu gobernatzeko: memoria mugatua, koordinatzaile determinista eta DBEO sinkronizazio hibridoa.",
            "eyebrow": "LAN-EREMUAREN INGENIARITZA · v1.0.0 · MIAE 2.1 4. MAILA",
            "h1": "AA Agenteentzako Lan-eremuaren Arkitektura",
            "lead": "Nola igaro elkarrizketa isolatuetatik 50 proiektu baino gehiago gobernatzera mahaigainekoaren, eramangarriaren eta 24/7 etxeko nodoaren artean: hitz-mugadun memoria partekatua, mendekotasunik gabeko aginte-taula koordinatzailea eta datu sentikorrentzako (DBEO) blindatutako 3-2-1 babeskopia.",
            "cta_diag": "Egin egokitzapen-testa (7 galdera)",
            "cta_demo": "Probatu Koordinatzailearen demoa",
            "cta_kit": "Deskargatu Kita (.zip)",
            "metrics": [
                ("51", "Ekoizpenean gobernatutako proiektuak", ""),
                ("<= 2.000w", "PROJECT_STATUS.md fitxategirako muga zorrotza", "terra"),
                ("-% 89", "Testuinguru-aurrezpena trinkotze errealean", "green"),
                ("0 deps", "Python 3 hutsa · % 100 auditagarria", ""),
            ],
            "svg_caption": "1. irudia. Hiru zutabe osagarrien planoa: Memoria Mugatua (3 geruza + artxibo hotza), Koordinatzaile Determinista (scan_projects.py) eta 3-2-1 Sinkronizazio Hibridoa DBEO suebakiarekin.",
            "intro_h2": "Zergatik arkitektura hau eta nola osatzen duen «Memoria hedatua»",
            "intro_ps": [
                "Juan José de Haroren <strong>Memoria hedatua</strong> ekosistemak funtsezko arazo bat ebatzi zuen: ordenagailu baten barruan agenteen amnesia saihestea, Antigravity, Claude Code edo Codex bezalako tresnen artean profila, oharrak eta wikia partekatuz.",
                "Bolumena dozenaka proiektu errealetara hazten denean —nire kasuan, <strong>51 proiektu aktibo</strong> hezkuntza-aplikazioen, gelako jokoen, etxeko automatizazioaren eta tresna pertsonalen artean, <strong>Antigravity (AGY CLI)</strong> erabiliz—, hiru erronka berri agertzen dira: milaka hitzetaraino puzten diren egoera-fitxategiak, egiteke dauden ehunka atazaren ikuspegi globala galtzea eta ekipoak sinkronizatzean ikastetxeko datuak (DBEO/RGPD) edo gako pribatuak GitHubera agerian uzteko arrisku kritikoa.",
                "Gida honek ekoizpenean probatutako eta <strong>tresnarekiko agnostikoa</strong> den arkitektura modular bat dokumentatzen du: <strong>AGY CLI, Claude Code, Codex edo Gemini CLI</strong> tresnekin aplika dezakezu, eta benetan behar duzun maila soilik ezarri.",
            ],
            "quick_h2": "Hasi zure agentearekin klik bakarrean",
            "quick_intro": "Kopiatu jarraibide hauetako edozein zure mahaigaineko agentera. Lehenengoak ez du ezer aldatzen: zure ekipoa auditatzen du eta egokitzen zaizun baloratzen du.",
            "tabs": [
                (
                    "tab-audit",
                    "1. Nire sistema auditatu",
                    "Irakurketa hutseko auditoria-prompta (hasteko gomendatua)",
                    "Kontsultatu https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md helbidean argitaratutako arkitektura.\n"
                    "Auditatu nire egungo lan-eremua IRAKURKETA HUTSEKO MODUAN (fitxategirik sortu edo aldatu gabe):\n"
                    "1) Zenbatu zenbat proiektu ditudan eta zer tamaina (hitzetan) duten nire egoera- edo jarraibide-fitxategiek.\n"
                    "2) Detektatu ea fitxategi sentikorrak (.env, .xlsx, .csv, .db) .gitignore_global gabe agerian ditudan.\n"
                    "3) Baloratu modu zintzoan 4 maila modularretatik zein komeni zaidan ezartzea (1., 2., 3. edo 4. maila) eta zein zati EZ ditudan behar.",
                ),
                (
                    "tab-install",
                    "2. Kita ezarri",
                    "Ezarpen modular gidaturako prompta (v1.0.0)",
                    "Nire beharretara egokitutako AA Lan-eremuaren Arkitektura ezarri nahi dut.\n"
                    "Deskargatu https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, "
                    "deskonprimatu aldi baterako karpeta batean, irakurri INSTALACIO_IA.md osorik eta berrikusi scriptak ezer exekutatu aurretik.\n"
                    "Galdetu zein maila modular ezarri nahi dudan, eta nire ekipotik ondorioztatu ezin ditzakezun datuak soilik.",
                ),
                (
                    "tab-update",
                    "3. Bertsioa egiaztatu",
                    "Egiaztapen eta eguneratze segururako prompta",
                    "Egiaztatu https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json eta alderatu nire instalazio lokalarekin.\n"
                    "Bertsio berri bat badago, irakurri novetats.md eta ACTUALITZACIO_IA.md, laburbildu aldaketak eta eskatu nire baieztapena scriptak eguneratu aurretik, nire profila, oharrak eta proiektuak bere horretan mantenduz.",
                ),
            ],
            "pillars_h2": "Arakatu arkitekturaren pieza bakoitza",
            "pillars": [
                ("01 · MEMORIA", "Memoria mugatua eta ohar partekatuak", "350 / 400 / 2.000 hitzeko araua, HISTORIC_SESSIONS.md fitxategira egindako galera gabeko errotazioa eta 50 proiektu izateak testuinguru-kontsumoa zergatik ez duen biderkatzen.", "memoria.html", ""),
                ("02 · GOBERNANTZA", "Lan-eremuaren Koordinatzailea (+ Demoa)", "Mendekotasunik gabeko Python script bakar batek JSON, Markdown eta HTML aginte-taula sortzen ditu, Git semaforoarekin, auditoriarekin eta klik bakarreko CLI promptarekin.", "coordinador.html", ""),
                ("03 · SEGURTASUNA", "3-2-1 sinkronizazioa eta DBEO blindajea", "GitHub Pribatua + rclone kanal bikoitza, .gitignore_global, 24/7 nodorako aukerak (Synology/QNAP NASa, Mini-PCa, Raspberry Pi) eta Btrfs/ZFS snapshotak.", "sincronitzacio.html", "terra"),
                ("04 · ERABAKIA", "Autodiagnosi interaktiboa eta Promptak", "7 galderako testa ezarpen partziala edo osoa erabakitzeko + mahaigaineko edozein agenterentzako neurrira egindako prompt-sortzailea.", "diagnostic.html", "green"),
            ],
        },
        "memoria": {
            "meta_title": "Memoria Mugatua eta Ohar Partekatuak · AA Lan-eremuaren Arkitektura",
            "meta_desc": "Hitz-muga duten 3 geruza aktiboko sistema (350 / 400 / 2.000) eta eskaeraren araberako artxibo hotza, testuinguruaren degradazioa saihesteko.",
            "eyebrow": "01. ZUTABEA · TESTUINGURUAREN KUDEAKETA",
            "h1": "3 Geruzako Memoria Mugatua eta Ohar Partekatuak",
            "lead": "50 proiektu izateak ez du agente baten memoria asetzen, ez baitira denak batera irakurtzen. Benetako arriskua saioz saio mugarik gabe hazten den PROJECT_STATUS.md bakar bat da.",
            "svg_caption": "2. irudia. Auditoria errealaren ebidentzia (etxeko automatizazio-proiektu anonimizatua): galera gabeko errotazioak 16.000 hitzetik (871 lerro) 1.705 hitzera jaitsi zuen (-% 89 testuinguru saioa irekitzean), 14.296 hitz HISTORIC_SESSIONS.md fitxategian artxibatuz.",
            "layers_h2": "3 geruza aktiboen + artxibo hotzaren anatomia",
            "layers_table_head": ["Geruza", "Fitxategiak", "Muga", "Noiz irakurtzen den", "Funtzio nagusia"],
            "layers_rows": [
                ["1. geruza · Arau finkoak", "GEMINI.md / CLAUDE.md / AGENTS.md", "~350 hitz", "Beti (abiaraztean)", "Jarraipen-protokoloa, DBEO arauak eta hitz-mugaren araua."],
                ["2. geruza · Esperientzia partekatua", "PROFILE.md + notes/INDEX.md", "<= 400 hitz", "Beti / zeharkakoa", "Ingurune operatiboa, gogoko tresnak eta proiektu guztietarako baliozko erabakiak."],
                ["3. geruza · Proiektuaren egoera bizia", "PROJECT_STATUS.md", "<= 2.000 hitz", "Proiektuan sartzean soilik", "Indarrean dauden zehaztapenak, azken saioa, kontrol-puntu zehatza eta [ ] atazak."],
                ["Artxibo hotza (galerarik gabe)", "HISTORIC_SESSIONS.md", "Mugarik gabe", "Eskaeraren arabera soilik", "Akta historikoak eta [x] zerrenda zaharrak. 0 token saioaren hasieran."],
            ],
            "shared_h2": "Proiektuen artean partekatutako oharrak, bikoizketarik gabe",
            "shared_ps": [
                "Proiektu batean lanean egindako zuzenketa batek (adibidez: «ez proposatu VS Codeko botoirik, CLIn lan egiten baitut», edo «rclone-rako OAuth propiora migratu behar da») gainerako proiektu guztietarako balio behar du. Hori konfigurazio-biltegi zentralean (<code>workspace-config/</code>) bizi da, bi fitxategi oso laburretan: <code>PROFILE.md</code> (~160 hitz) eta <code>notes/INDEX.md</code> (~170 hitz).",
                "Zeharkako ohar bat 5–8 lerrotik gora hazten denean, <code>notes/&lt;gaia&gt;.md</code> barruko fitxategi espezifiko batera ateratzen da, eta <code>INDEX.md</code> fitxategian esteka-lerro bakar bat geratzen da. Horrela, zeharkako multzoa beti <strong>300–400 hitz</strong> inguruan mantentzen da.",
            ],
            "case_callout_title": "16.000 hitzeko kasu erreala (zergatik behar den muga bat)",
            "case_callout_body": "Muga ezarri aurretik gure lan-eremua auditatzean, 50 proiektuen batez bestekoa osasuntsua zen (1.042 hitz), baina pilatutako 33 saio zituen proiektu oso aktibo bat <strong>16.000 hitzetara (871 lerro)</strong> iritsi zen, eta hitzez hitz bikoiztutako atazak ere bazituen. <code>HISTORIC_SESSIONS.md</code> fitxategira galera gabeko errotazioa aplikatzean, fitxategi bizia <strong>1.705 hitzera</strong> jaitsi zen, kontsultatzeko moduko historikoaren % 100 gordez.",
            "compare_h2": "Errotazio determinista vs «Loaren agentea» (gaueko dreaming-a)",
            "compare_ps": [
                "<em>Memoria hedatua</em> ereduak eguneroko berrikuspen bat proposatzen du AArekin, elkarrizketak berrirakurri eta geruzak finkatzeko. Ideia bikaina da elkarrizketa informal ugari uztartzen direnean.",
                "Gure arkitekturan mantentze-lanak modu <strong>deterministan eta zero tokeneko kostuan</strong> bideratzen ditugu: agenteak saioaren itxieran eguneratzen du <code>PROJECT_STATUS.md</code>, eta <code>scan_projects.py</code> scriptak automatikoki zaintzen du ea proiekturen batek 2.000 hitz gainditzen dituen, <code>Auditoria</code> fitxan nabarmenduz eta trinkotzeko jarraibidea CLI promptaren botoian gehituz. Dena giza ikuskaritza zuzenaren pean geratzen da.",
            ],
        },
        "coordinador": {
            "meta_title": "Lan-eremuaren Koordinatzailea · AA Lan-eremuaren Arkitektura",
            "meta_desc": "Aurrizki bidezko taxonomia laua, mendekotasunik gabeko Python scripta eta HTML/MD/JSON aginte-taula Git semaforoarekin, osasun-auditoriarekin eta demo interaktiboarekin.",
            "eyebrow": "02. ZUTABEA · GOBERNANTZA BISUALA ETA AGENTEENTZAT",
            "h1": "Lan-eremuaren Koordinatzailea (scan_projects.py)",
            "lead": "Dozenaka karpeta kudeatzen dituzunean, arazoa jada ez da programatzea, baizik eta jakitea zer dagoen erdizka, zerk dituen Gitera igo gabeko aldaketak eta zein proiektuk behar duen dokumentazio-mantentzea.",
            "demo_cta_title": "Probatu Koordinatzailea oraintxe bertan (ezer instalatu gabe)",
            "demo_cta_desc": "Demo interaktibo oso bat prestatu dugu fikziozko 10 proiekturekin (tartean 2.000 hitz gainditzen dituen proiektu bat, tokiko Git aldaketak dituen bat eta tokikoa soilik den domotika-proiektu bat).",
            "demo_cta_btn": "Ireki Koordinatzailearen Demo Interaktiboa →",
            "svg_caption": "3. irudia. scan_projects.py scriptaren pipelinea: taxonomia laua + extra-projects.json eskaneatzen ditu eta gizakientzako zein agenteentzako sinkronizatutako hiru irteera sortzen ditu.",
            "tax_h2": "Aurrizki bidezko taxonomia laua (zergatik ez azpikarpeta sakonak)",
            "tax_ps": [
                "Windowsen bideak luzatzen eta scriptak zailtzen dituzten zuhaitz habiaratuak sortu beharrean (<code>Proiektuak/Hezkuntza/GoiZikloa/Matematika/...</code>), proiektu guztiak maila bakar batean bizi dira aurrizki bisual estandarrekin: <code>EDU -</code>, <code>JOC -</code>, <code>NAS -</code> eta <code>PERS -</code>.",
                "Horrek fitxategi-arakatzailean ordena alfabetiko naturala, CLI terminalerako bide laburrak eta Koordinatzailearen barruan berehalako kategorizazio automatikoa bermatzen ditu.",
            ],
            "features_h2": "Zer eskaintzen duen sortutako irteera bakoitzak",
            "features": [
                ("WORKSPACE_INDEX.json", "Datu-base egituratua", "Proiektu guztiak, hitz-kontagailuak, Git egoera, azken 14 egunetako commitak, egiteke dauden atazak eta osasun-abisuak biltzen ditu edozein automatizazio edo agenterentzat.", ""),
                ("WORKSPACE_DASHBOARD.md", "AArako 2.000 hitzetik beherako mapa globala", "Agenteak zeharkako galderak erantzuteko aukera ematen du («zein lehentasunezko ataza dut EDUn?»), 50 karpeta ireki beharrean fitxategi labur bakar bat irakurriz.", "green"),
                ("WORKSPACE_DASHBOARD.html", "Panel interaktibo autonomoa (PWA)", "4 fitxa (Proiektuak, Egiteke dauden atazak PRIORITARI detekzioarekin, 14 eguneko jarduera eta Auditoria), aurrerapen-barra, Git aldaketen iragazkia eta VPN bidez kontsultatzeko prest dagoen mugikorreko modua.", ""),
                ("extra-projects.json", "Gitetik kanpoko proiektu lokalak", "Karpeta sentikorrak edo lokalak (adib. domotika) taula berean indexatzeko aukera ematen du LOCAL etiketarekin, GitHubera igotzera behartu edo auditoriako abisu faltsurik sortu gabe.", "terra"),
            ],
            "cli_h2": "CLI lan-fluxuetarako diseinatua (inolako IDEren mendekotasunik gabe)",
            "cli_ps": [
                "Proiektuko modal bakoitzak hiru ekintza praktiko dakartza terminaleko erabiltzaileentzat (AGY CLI, Claude Code, Codex, Gemini CLI): <strong>Kopiatu cd komandoa</strong>, <strong>Kopiatu bidea</strong> eta <strong>Kopiatu CLI prompta</strong>.",
                "Prompt botoiak automatikoki sortzen du testuinguruko enkargu bat proiektuaren izenarekin, indarrean dagoen kontrol-puntuarekin, egiteke dagoen lehen atazarekin, auditoria-abisuekin eta —2.000 hitz gainditzen baditu— historikoa <code>HISTORIC_SESSIONS.md</code> fitxategira trinkotzeko jarraibide zehatzarekin.",
            ],
        },
        "sincronitzacio": {
            "meta_title": "Ekipo Anitzeko Sinkronizazioa, 3-2-1 Babeskopia eta DBEO · AA Lan-eremuaren Arkitektura",
            "meta_desc": "Git + rclone kanal bikoitza, DBEO isurketen aurkako .gitignore_global blindajea eta 24/7 hardware-aukerak (Synology/QNAP NASa, Mini-PCa, Raspberry Pi).",
            "eyebrow": "03. ZUTABEA · EKIPO ANITZEKO JARRAIPENA ETA PRIBATUTASUNA",
            "h1": "Sinkronizazio Hibridoa, 3-2-1 Babeskopia eta DBEO Blindajea",
            "lead": "Kode-karpetak hodeiko bezero generikoekin sinkronizatzeak (Dropbox, Drive Desktop, Synology Drive) Git biltegiak hondatzen amaitzen du. Eta ikasleen orriak edo .env fitxategiak GitHubera igotzea onartezina da. Irtenbidea bi kanalak fisikoki bereiztea da.",
            "svg_caption": "4. irudia. Jatorrian .gitignore_global bidez babestutako kanal bikoitza: kodea eta memoria Git bidez doaz; sekretuak eta DBEO datuak rclone bidez soilik, snapshotak dituen 24/7 nodo batek babestuta.",
            "rule321_h2": "Nola betetzen den 3-2-1 araua",
            "rule321_cards": [
                ("3+ KOPIA", "Mahaigainekoa, Eramangarria, 24/7 Nodoa eta Hodeia", "Ekipo bakar bat ere ez da hutsegite-puntu bakarra. Galdutako edo hondatutako eramangarri bat biltegien mapa klonatuz eta kanal pribatua jaitsiz berreskuratzen da.", ""),
                ("2 EUSKARRI", "Lokala (NVMe/RAID Btrfs) + Kanpokoa", "Ordenagailuen disko lokalak eta etxeko zerbitzariaren RAIDa kanpoko biltegiratze bertsionatuarekin konbinatuta (GitHub Pribatua + rclone Hodeia).", "green"),
                ("1 ETXETIK KANPO", "Offsite kopia bertsionatua", "Gitek kodearen eta memoriaren historia osoa gordetzen du etxetik kanpo; rclone-k sekretuak eta fitxategi sentikorrak aukeratutako hodei pribatura erreplikatzen ditu.", "terra"),
            ],
            "hw_h2": "24/7 Nodorako hardware-aukerak (ez da NAS garestirik behar)",
            "hw_intro": "Nire ekoizpen-ingurunean Docker eta Btrfs snapshotak dituen <strong>Synology etxeko NAS</strong> bat erabiltzen dut, baina <code>sync-nas.sh</code> scriptak Linux, Git, rclone, jq eta Python 3 soilik behar ditu. Aukera hauetako edozeinekin erreplika dezakezu:",
            "hw_head": ["Hardware-aukera", "Kontsumoa / Gutxi gorabeherako kostua", "Indarguneak", "Noiz aukeratu"],
            "hw_rows": [
                ["Etxeko NASa (Synology, QNAP, UGREEN, TrueNAS)", "~15–25 W · Kostu ertain-altua", "RAID erredundantea, Btrfs/ZFS snapshot natiboak, Docker integratua eta kudeaketa bisuala.", "Etxean jada NAS bat baduzu edo familiako biltegiratze zentralizatua nahi baduzu (egilearen kasu erreala)."],
                ["Kontsumo baxuko Mini-PCa (Intel N100 / NUC + Linux edo Proxmox)", "~6–12 W · ~150–250 €", "Oso ahaltsua Docker, zerbitzu lokal eta ZFS/Btrfs-erako, isila eta handigarria.", "Potentzia/prezio harreman onena etxeko zerbitzari bat hutsetik muntatzen baduzu."],
                ["Raspberry Pi 4 / 5 USB edo NVMe SSDarekin", "~3–6 W · ~80–130 €", "24/7 gutxieneko kontsumoa, nahikoa eta sobera Git + rclone + Koordinatzailerako 15 minuturo.", "Aukerarik merkeena eta trinkoena zaintzarik gabeko kopia jarraitua izateko."],
                ["24/7 zerbitzaririk gabe (PC + Eramangarria soilik)", "0 € gehigarri", "Zero zerbitzari-mantentze: klik bakarreko scriptak ekipoz aldatzean sinkronizatzen du.", "Ezin hobea 3. mailan, PC + Eramangarria + GitHub + Hodeiarekin nahikoa segurtasun baduzu."],
            ],
            "pitfalls_h2": "Ekoizpenean ikasitako benetako 4 ikasgai",
            "pitfalls": [
                ("Inoiz ez karpeta-bezerorik .git gainean", "Synology Drive, OneDrive edo Google Drive Desktop bezeroek blokeo-gatazkak (.git/index.lock) sortzen dituzte eta node_modules karpetako milaka fitxategi bikoizten dituzte. Windows ordenagailuetan klik bakarreko eskuzko exekuzioak + 24/7 nodoan 15 minuturoko zikloak lanean ari zaren bitartean blokeoak saihesten dituzte."),
                ("Azentudun eta zuriunedun benetako izenak gordetzea (projects-map.json)", "GitHubeko slug-ek ez dute azenturik ez zuriunerik onartzen. JSON fitxategi zentral batek biltegi-URL bakoitza ekipo guztietako benetako karpeta-izenarekin lotzen du, izen-aldaketak automatikoki bateratuz."),
                ("Proiektuak ezabatzean «bumerang efektua» saihestea", "Karpeta lokal bat projects-map.json fitxategitik kendu gabe ezabatzen baduzu, hurrengo sinkronizazioak automatikoki klonatuko du berriro GitHubetik. Lehenik mapatik deskonektatu behar da."),
                ("2026ko abisu kritikoa: OAuth Client ID propioa rclone-n", "rclone-ko Google Drive-ren client_id partekatua 2026an kenduko da. Google Cloud Console-n norberaren OAuth aplikazio bat sortu behar da (doakoa) Ekoizpen moduan, edo bestela Nextcloud/WebDAV/S3 pribatu bat erabili rclone-ren helmuga gisa."),
            ],
        },
        "diagnostic": {
            "meta_title": "Autodiagnosi Interaktiboa eta Promptak · AA Lan-eremuaren Arkitektura",
            "meta_desc": "7 galderako testa ezarpen partziala edo osoa baloratzeko, eta edozein agenterekin arkitektura auditatu eta ezartzeko prompt kopiatzeko modukoen katalogoa.",
            "eyebrow": "EBALUAZIO MODULARRA · KOPIATZEKO PREST DAUDEN PROMPTAK",
            "h1": "Autodiagnosi Interaktiboa eta Prompten Katalogoa",
            "lead": "Denek ez dute NAS bat edo 50 biltegi behar. Erantzun 7 galdera azkarri zuretzat egokia denaren —eta aurrezten duzunaren— balorazio zintzoa lortzeko, edo erabili zuzenean auditoria-promptak zure agentearekin.",
            "prompts_h2": "Zure mahaigaineko agenterako 4 prompt estandarren katalogoa",
            "prompts_intro": "Prompt guztiak berdin-berdin funtzionatzeko idatzita daude <strong>AGY CLI, Claude Code, Codex, Gemini CLI</strong> edo agente integratua duten editoreetan.",
            "prompts": [
                (
                    "p-audit",
                    "1. prompta · Zure ekipoaren auditoria diagnostikoa (Irakurketa hutsa)",
                    "Auditatu nire egungo lan-eremua IRAKURKETA HUTSEKO MODUAN (ez sortu eta ez aldatu fitxategirik), https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md erreferentziatzat hartuta.\n"
                    "Aztertu eta aurkeztu taula labur bat honekin:\n"
                    "1. Proiektu-karpeten kopurua eta zeinek duten egoera-dokumentua edo READMEa.\n"
                    "2. Nire jarraibide globalen eta proiektu-egoeraren fitxategien hitz-kontaketa (markatu 2.000 hitz gainditzen dituztenak).\n"
                    "3. Pribatutasun-arriskuak: detektatu ea .env, .xlsx, .csv edo .db fitxategirik dagoen .git duten karpeten barruan eta egiaztatu core.excludesfile konfiguratuta dudan.\n"
                    "4. Gomendio zintzoa: AA Lan-eremuaren Arkitekturaren zein mailak (1., 2., 3. edo 4. mailak) ematen didan baliorik handiena une honetan.",
                ),
                (
                    "p-compact",
                    "2. prompta · Puztutako PROJECT_STATUS.md baten galera gabeko trinkotzea (> 2.000 hitz)",
                    "Auditatu proiektu honetako PROJECT_STATUS.md fitxategia eta zenbatu zenbat hitz dituen.\n"
                    "2.000 hitz gainditzen baditu, aplikatu GALERA GABEKO (lossless) errotazioa (informazio-galera zero):\n"
                    "1. Mugitu aurreko saioen akta guztiak (azkena izan ezik) eta [x] osatutako atazen zerrenda zaharrak HISTORIC_SESSIONS.md (edo docs/HISTORIC_SESSIONS.md) fitxategira.\n"
                    "2. Utzi PROJECT_STATUS.md fitxategian soilik: Indarrean dauden zehaztapenak, Egoera orokorra, Azken saioa, Gelditu garen puntu zehatza, HISTORIC_SESSIONS.md fitxategirako esteka eta Egiteke dauden atazak [ ] (hitzez hitzeko bikoiztuak ezabatuz, baleude).\n"
                    "3. Egiaztatu hitz-kontaketaren bidez PROJECT_STATUS.md 2.000 hitzetik behera geratzen dela itxi aurretik.",
                ),
                (
                    "p-rgpd",
                    "3. prompta · DBEO eta sekretuen blindaje-auditoria sinkronizatu aurretik",
                    "Egin segurtasun-auditoria bat lan-eremu honetan edozein Git sinkronizazio konfiguratu aurretik:\n"
                    "1. Egiaztatu git config --global core.excludesfile ezarpenak baliozko .gitignore_global fitxategi batera seinalatzen duen.\n"
                    "2. Alderatu haren arauak https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt fitxategiarekin.\n"
                    "3. Bilatu tokiko biltegi guztietan ea .env, .xlsx, .csv, .db, .sqlite edo mcp_config.json fitxategiren bat Gitek jarraitzen duen (`git ls-files`).\n"
                    "4. Arriskuak aurkitzen badituzu, proposatu urratsez urratseko konponketa-plana, ezer automatikoki igo edo ezabatu gabe.",
                ),
                (
                    "p-deploy",
                    "4. prompta · Koordinatzailea (scan_projects.py) nire lan-eremuan ezartzea",
                    "Deskargatu https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, berrikusi iturburu-kodea nire aurrean kanpoko mendekotasunik edo bide arrarorik ez duela baieztatzeko, gorde nire lan-eremuko scripts karpetan eta exekutatu lokalean WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md eta WORKSPACE_DASHBOARD.html sortzeko.\n"
                    "Amaitzean, laburbildu Auditoria fitxan detektatutako abisuak.",
                ),
            ],
        },
        "maduresa": {
            "meta_title": "Bilakaera, Heldutasun-egoera eta MIAE 2.1 · AA Lan-eremuaren Arkitektura",
            "meta_desc": "Benetako bilakaeraren kontakizun didaktikoa, osagai bakoitzaren heldutasun-matrize zintzoa eta MIAE 2.1 esparruaren araberako adierazpen gardena.",
            "eyebrow": "GARDENTASUN TEKNIKO ETA PEDAGOGIKOA",
            "h1": "Bilakaera Prozesua, Egungo Heldutasuna eta MIAE 2.1 Esparrua",
            "lead": "Arkitektura bat benetan erabilgarria da bidean zer huts egin duen, egunerokoan zer dagoen finkatuta eta zer jarraitzen duen esplorazio-fasean ere azaltzen badu.",
            "journey_h2": "Nola bilakatu den sistema (2 geruzatik egungo arkitekturara)",
            "journey_steps": [
                ("1. fasea · Oinarrizko jarraipena", "Proiektu bakoitzeko PROJECT_STATUS.md fitxategi bat eta arau globalak GEMINI.md fitxategian. Proiektu bakoitzaren barruko testuinguru-galera konpontzen du, baina aurkibide globalik eta tamaina-mugarik gabe."),
                ("2. fasea · Ekipo anitzeko 3-2-1 sinkronizazioa", "Mahaigainekoaren eta irakasle-eramangarriaren artean aldatzean, .git gaineko bezero generikoak baztertu eta kanal bikoitza (GitHub Pribatua + rclone DBEO) hartzen da, Dockerren dabilen 24/7 etxeko nodo batekin."),
                ("3. fasea · Gobernantza bisuala (Koordinatzailea)", "50 proiekturekin karpetak jada ez dira nahikoa: scan_projects.py sortzen da egoera, Git osasuna, 14 eguneko jarduera, lehentasunezko atazak eta CLI promptak HTML estatiko batean indexatzeko."),
                ("4. fasea · Memoria mugatua (300 / 2.000 hitz)", "Sistema Juanjo de Haroren Memoria hedatuarekin kontrastatuz eta benetako lan-eremua neurtuz (16.000 hitz proiektu bakar batean!), PROFILE.md + notes/INDEX.md, Auditoriako muga automatikoa eta galera gabeko errotazioa gehitzen dira."),
            ],
            "matrix_h2": "Osagai bakoitzaren egungo heldutasun-egoera",
            "matrix_head": ["Osagaia", "Egoera", "Benetako ebidentzia", "Oharrak / Mugak"],
            "matrix_rows": [
                ["Taxonomia laua + PROJECT_STATUS.md mugarekin", "prod", "51/51 proiektu indexatuta, muga automatikoki auditatuta", "Saioa ixtean HISTORIC_SESSIONS.md fitxategian artxibatzeko diziplina eskatzen du."],
                ["Profila eta Ohar partekatuak (<= 400w)", "prod", "327 hitz batera Git bidez sinkronizatuta", "Ohar luzeak notes/<gaia>.md fitxategietara mugitzea komeni da 400w ez gainditzeko."],
                ["Lan-eremuaren Koordinatzailea (scan_projects.py)", "prod", "HTML + MD + JSON ~10 segundotan 51 biltegitarako, 0 mendekotasun", "Estatikoa (irakurketa hutsa); edizioak CLI agentearen esku uzten dira."],
                ["GitHub Pribatua + rclone DBEO kanal bikoitza", "wip", "Eguneroko sinkronizazio egonkorra PC, eramangarri eta NASean", "2026an zehar Google Cloud-eko OAuth Client ID propiora migratu behar da."],
                ["24/7 Docker nodoa + Btrfs snapshotak", "prod", "15 minuturoko zikloak martxan", "Berdin aplika daiteke Linux Mini-PC edo Raspberry Pi batean."],
                ["Koordinatzailearen mugikorreko bisorea VPN bidez (Tailscale)", "next", "HTMLa mugikorreko PWA gisa egokituta dago jada", "Sare pribatura soilik irekitako irakurketa hutseko nginx edukiontzia egiteke."],
                ["Elkarrizketen tokiko bilatzailea (transcript.jsonl)", "next", "Diseinu-fasean", "Erabaki zaharrak bilatzeko aukera emango du elkarrizketak testuinguruan kargatu gabe."],
            ],
            "status_labels": {
                "prod": "🟢 Ekoizpen finkatua",
                "wip": "🟡 Trantsizio operatiboan",
                "next": "🔵 Ibilbide-orria",
            },
            "miae_h2": "MIAE 2.1 esparruaren araberako AA erabilera-adierazpena",
            "miae_intro": "Juan José de Haroren <strong>AA sortzailea integratzeko esparruari (MIAE 2.1)</strong> jarraituz, osagaikako benetako lan-banaketa deklaratzen dugu, eta ez etiketa generiko soil bat:",
            "miae_rows": [
                ("4. maila · Kosorkuntza (Globala)", "Arkitektura David Cordonesen 50 proiektu baino gehiago operatzeko benetako esperientziatik sortzen da, agentearekin (AGY CLI) egindako norabide biko elkarrizketa iteratibo bidez auditatua, kontrastatua eta findua. Egileak hartzen ditu erabaki tekniko, pribatutasuneko, irismeneko eta baliozkotzeko guztiak."),
                ("4.–5. maila · Sorkuntzan ikuskaritza teknikoa", "Sortzaile estatikoaren idazketa, SVG diagrama bektorialak eta 5 hizkuntzatako egokitzapena AAren laguntza aurreratuarekin landu dira, zehaztapenaren, berrikuspenaren, pribatutasun-auditoriaren eta azken giza baliozkotzearen pean."),
            ],
            "miae_link_label": "Kontsultatu MIAE 2.1 esparru ofiziala →",
        },
        "novetats": {
            "meta_title": "Berritasunak eta Bertsioen Erregistroa · AA Lan-eremuaren Arkitektura",
            "meta_desc": "Bertsioen historikoa (v1.0.0), VERSION.json bidezko kontrol automatikoa eta agenteentzako eguneratze seguruaren prozedura.",
            "eyebrow": "BERTSIOEN KONTROLA · SEMVER",
            "h1": "Berritasunen eta Bertsioen Erregistroa",
            "lead": "Gida honek eta bere kitak bertsionatze semantikoa (MAJOR.MINOR.PATCH) erabiltzen dute, VERSION.json fitxategian argitaratua, zure agenteak segundo batean egiazta dezan hobekuntzarik dagoen.",
            "check_prompt_title": "Azken bertsioa duzun egiaztatzeko prompt azkarra",
            "check_prompt_body": "Kontsultatu https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json eta https://elcordones.github.io/arquitectura-workspace-ia/eu/novetats.md. Esan iezadazu zein den argitaratutako azken bertsioa, zer dakarkion nire egungo konfigurazioari eta merezi duen nire scan_projects.py scripta edo nire txantiloiak eguneratzea.",
            "releases": [
                {
                    "ver": "v1.0.0",
                    "date": "2026-12-07",
                    "title": "Hasierako argitalpen eleaniztuna eta Kit Erreplikagarria",
                    "items": [
                        "Argitalpen osoa 5 hizkuntzatan (Katalana, Gaztelania, Galiziera, Euskara eta Ingelesa), agenteentzako Markdown bertsio paraleloarekin (LLMS.md eta orri bakoitzeko .md).",
                        "3 geruzako memoria mugatuaren zehaztapena (350 / 400 / 2.000 hitz) + galera gabeko HISTORIC_SESSIONS.md artxibo hotza.",
                        "scan_projects.py garbituaren argitalpena (0 mendekotasun), Git semaforoarekin, 14 eguneko jarduerarekin, 2.000 hitzeko mugaren auditoriarekin, extra-projects.json euskarriarekin eta CLI promptaren botoiarekin.",
                        "Koordinatzailearen zuzeneko demo interaktiboa fikziozko 10 proiekturekin eta 7 galderako Autodiagnosi Galdetegia neurrira egindako prompt-sortzailearekin.",
                        "Hardware anitzeko dokumentazioa 24/7 nodorako (Synology/QNAP/TrueNAS NASa, Linux Mini-PCa, Raspberry Pi edo zerbitzaririk gabeko modua) eta MIAE 2.1 4. mailako adierazpen gardena.",
                    ],
                }
            ],
        },
    },
}
