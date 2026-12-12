# Bilakaera Prozesua eta Egungo Heldutasun-egoera

> Arkitektura bat benetan erabilgarria da bidean zer huts egin duen, egunerokoan zer dagoen finkatuta eta zer jarraitzen duen esplorazio-fasean ere azaltzen badu.

## Nola bilakatu den sistema (2 geruzatik egungo arkitekturara)

- **1. fasea · Oinarrizko jarraipena**: Proiektu bakoitzeko PROJECT_STATUS.md fitxategi bat eta arau globalak GEMINI.md fitxategian. Proiektu bakoitzaren barruko testuinguru-galera konpontzen du, baina aurkibide globalik eta tamaina-mugarik gabe.
- **2. fasea · Ekipo anitzeko 3-2-1 sinkronizazioa**: Mahaigainekoaren eta irakasle-eramangarriaren artean aldatzean, .git gaineko bezero generikoak baztertu eta kanal bikoitza (GitHub Pribatua + rclone DBEO) hartzen da, Dockerren dabilen 24/7 etxeko nodo batekin.
- **3. fasea · Gobernantza bisuala (Koordinatzailea)**: 50 proiekturekin karpetak jada ez dira nahikoa: scan_projects.py sortzen da egoera, Git osasuna, 14 eguneko jarduera, lehentasunezko atazak eta CLI promptak HTML estatiko batean indexatzeko.
- **4. fasea · Memoria mugatua (350 / 400 / 2.000 hitz)**: Sistema Juan José de Haroren Memoria hedatuarekin eta ChatGPT-IA-edu eta Vibe Coding Educativo irakasle-komunitateekin kontrastatuz —eta benetako lan-eremua neurtuz (16.000 hitz proiektu bakar batean!)—, PROFILE.md + notes/INDEX.md, Auditoriako muga automatikoa eta galera gabeko errotazioa gehitzen dira.

## Osagai bakoitzaren egungo heldutasun-egoera

| Osagaia | Egoera | Benetako ebidentzia | Oharrak / Mugak |
| --- | --- | --- | --- |
| Taxonomia laua + PROJECT_STATUS.md mugarekin | 🟢 Ekoizpen finkatua | +50 proiektu indexatuta, muga automatikoki auditatuta | Saioa ixtean HISTORIC_SESSIONS.md fitxategian artxibatzeko diziplina eskatzen du. |
| Profila eta Ohar partekatuak (<= 400w) | 🟢 Ekoizpen finkatua | ~330 hitz batera Git bidez sinkronizatuta | Ohar luzeak notes/<gaia>.md fitxategietara mugitzea komeni da 400w ez gainditzeko. |
| Lan-eremuaren Koordinatzailea (scan_projects.py) | 🟢 Ekoizpen finkatua | HTML + MD + JSON ~10 segundotan +50 biltegitarako, 0 mendekotasun | Estatikoa (irakurketa hutsa); edizioak CLI agentearen esku uzten dira. |
| GitHub Pribatua + rclone DBEO kanal bikoitza | 🟡 Trantsizio operatiboan | Eguneroko sinkronizazio egonkorra PC, eramangarri eta NASean | 2026an zehar Google Cloud-eko OAuth Client ID propiora migratu behar da. |
| 24/7 Docker nodoa + Btrfs snapshotak | 🟢 Ekoizpen finkatua | 15 minuturoko zikloak martxan | Berdin aplika daiteke Linux Mini-PC edo Raspberry Pi batean. |
| Koordinatzailearen mugikorreko bisorea VPN bidez (Tailscale) | 🟢 Ekoizpen finkatua | nginx:alpine edukiontzia (:ro) 127.0.0.1ean + tailscale serve | HTTPS sarbide pribatua tailnet barruan soilik; inoiz ez argitaratu funnel bidez. |
| Elkarrizketen tokiko bilatzailea (transcript.jsonl) | 🟢 Ekoizpen finkatua | kit/search_transcripts.py scripta (0 mendekotasun) | Gako-hitz, regex edo rol bidezko bilaketa elkarrizketak testuinguruan kargatu gabe. |

Pertsonaren eta AAren arteko osagaikako banaketa zehatza (MIAE 2.1 esparrua), irakasle-komunitateak edo pribatutasun-politika ezagutu nahi dituzu? Kontsultatu Kredituak eta gardentasuna. (credits.md)
