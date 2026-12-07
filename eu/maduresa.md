# Bilakaera Prozesua, Egungo Heldutasuna eta MIAE 2.1 Esparrua

> Arkitektura bat benetan erabilgarria da bidean zer huts egin duen, egunerokoan zer dagoen finkatuta eta zer jarraitzen duen esplorazio-fasean ere azaltzen badu.

## Nola bilakatu den sistema (2 geruzatik egungo arkitekturara)

- **1. fasea · Oinarrizko jarraipena**: Proiektu bakoitzeko PROJECT_STATUS.md fitxategi bat eta arau globalak GEMINI.md fitxategian. Proiektu bakoitzaren barruko testuinguru-galera konpontzen du, baina aurkibide globalik eta tamaina-mugarik gabe.
- **2. fasea · Ekipo anitzeko 3-2-1 sinkronizazioa**: Mahaigainekoaren eta irakasle-eramangarriaren artean aldatzean, .git gaineko bezero generikoak baztertu eta kanal bikoitza (GitHub Pribatua + rclone DBEO) hartzen da, Dockerren dabilen 24/7 etxeko nodo batekin.
- **3. fasea · Gobernantza bisuala (Koordinatzailea)**: 50 proiekturekin karpetak jada ez dira nahikoa: scan_projects.py sortzen da egoera, Git osasuna, 14 eguneko jarduera, lehentasunezko atazak eta CLI promptak HTML estatiko batean indexatzeko.
- **4. fasea · Memoria mugatua (300 / 2.000 hitz)**: Sistema Juanjo de Haroren Memoria hedatuarekin kontrastatuz eta benetako lan-eremua neurtuz (16.000 hitz proiektu bakar batean!), PROFILE.md + notes/INDEX.md, Auditoriako muga automatikoa eta galera gabeko errotazioa gehitzen dira.

## Osagai bakoitzaren egungo heldutasun-egoera

| Osagaia | Egoera | Benetako ebidentzia | Oharrak / Mugak |
| --- | --- | --- | --- |
| Taxonomia laua + PROJECT_STATUS.md mugarekin | 🟢 Ekoizpen finkatua | 51/51 proiektu indexatuta, muga automatikoki auditatuta | Saioa ixtean HISTORIC_SESSIONS.md fitxategian artxibatzeko diziplina eskatzen du. |
| Profila eta Ohar partekatuak (<= 400w) | 🟢 Ekoizpen finkatua | 327 hitz batera Git bidez sinkronizatuta | Ohar luzeak notes/<gaia>.md fitxategietara mugitzea komeni da 400w ez gainditzeko. |
| Lan-eremuaren Koordinatzailea (scan_projects.py) | 🟢 Ekoizpen finkatua | HTML + MD + JSON ~10 segundotan 51 biltegitarako, 0 mendekotasun | Estatikoa (irakurketa hutsa); edizioak CLI agentearen esku uzten dira. |
| GitHub Pribatua + rclone DBEO kanal bikoitza | 🟡 Trantsizio operatiboan | Eguneroko sinkronizazio egonkorra PC, eramangarri eta NASean | 2026an zehar Google Cloud-eko OAuth Client ID propiora migratu behar da. |
| 24/7 Docker nodoa + Btrfs snapshotak | 🟢 Ekoizpen finkatua | 15 minuturoko zikloak martxan | Berdin aplika daiteke Linux Mini-PC edo Raspberry Pi batean. |
| Koordinatzailearen mugikorreko bisorea VPN bidez (Tailscale) | 🔵 Ibilbide-orria | HTMLa mugikorreko PWA gisa egokituta dago jada | Sare pribatura soilik irekitako irakurketa hutseko nginx edukiontzia egiteke. |
| Elkarrizketen tokiko bilatzailea (transcript.jsonl) | 🔵 Ibilbide-orria | Diseinu-fasean | Erabaki zaharrak bilatzeko aukera emango du elkarrizketak testuinguruan kargatu gabe. |

## MIAE 2.1 esparruaren araberako AA erabilera-adierazpena

Juan José de Haroren AA sortzailea integratzeko esparruari (MIAE 2.1) jarraituz, osagaikako benetako lan-banaketa deklaratzen dugu, eta ez etiketa generiko soil bat:

- **4. maila · Kosorkuntza (Globala)**: Arkitektura David Cordonesen 50 proiektu baino gehiago operatzeko benetako esperientziatik sortzen da, agentearekin (AGY CLI) egindako norabide biko elkarrizketa iteratibo bidez auditatua, kontrastatua eta findua. Egileak hartzen ditu erabaki tekniko, pribatutasuneko, irismeneko eta baliozkotzeko guztiak.
- **4.–5. maila · Sorkuntzan ikuskaritza teknikoa**: Sortzaile estatikoaren idazketa, SVG diagrama bektorialak eta 5 hizkuntzatako egokitzapena AAren laguntza aurreratuarekin landu dira, zehaztapenaren, berrikuspenaren, pribatutasun-auditoriaren eta azken giza baliozkotzearen pean.

MIAE 2.1: https://jjdeharo.github.io/miae/eu/
