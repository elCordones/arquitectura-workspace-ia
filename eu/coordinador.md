# Lan-eremuaren Koordinatzailea (scan_projects.py)

> Dozenaka karpeta kudeatzen dituzunean, arazoa jada ez da programatzea, baizik eta jakitea zer dagoen erdizka, zerk dituen Gitera igo gabeko aldaketak eta zein proiektuk behar duen dokumentazio-mantentzea.

## Aurrizki bidezko taxonomia laua (zergatik ez azpikarpeta sakonak)

Windowsen bideak luzatzen eta scriptak zailtzen dituzten zuhaitz habiaratuak sortu beharrean (Proiektuak/Hezkuntza/GoiZikloa/Matematika/...), proiektu guztiak maila bakar batean bizi dira aurrizki bisual estandarrekin: EDU -, JOC -, NAS - eta PERS -.

Horrek fitxategi-arakatzailean ordena alfabetiko naturala, CLI terminalerako bide laburrak eta Koordinatzailearen barruan berehalako kategorizazio automatikoa bermatzen ditu.

## Zer eskaintzen duen sortutako irteera bakoitzak

- **WORKSPACE_INDEX.json (Datu-base egituratua)**: Proiektu guztiak, hitz-kontagailuak, Git egoera, azken 14 egunetako commitak, egiteke dauden atazak eta osasun-abisuak biltzen ditu edozein automatizazio edo agenterentzat.
- **WORKSPACE_DASHBOARD.md (AArako 2.000 hitzetik beherako mapa globala)**: Agenteak zeharkako galderak erantzuteko aukera ematen du («zein lehentasunezko ataza dut EDUn?»), 50 karpeta ireki beharrean fitxategi labur bakar bat irakurriz.
- **WORKSPACE_DASHBOARD.html (Panel interaktibo autonomoa eta mugikorrera egokitua)**: 4 fitxa (Proiektuak, Egiteke dauden atazak PRIORITARI detekzioarekin, 14 eguneko jarduera eta Auditoria), aurrerapen-barra, Git aldaketen iragazkia eta VPN bidez mugikorretik kontsultatzeko prest dagoen diseinu erantzunkorra.
- **extra-projects.json (Gitetik kanpoko proiektu lokalak)**: Karpeta sentikorrak edo lokalak (adib. domotika) taula berean indexatzeko aukera ematen du LOCAL etiketarekin, GitHubera igotzera behartu edo auditoriako abisu faltsurik sortu gabe.

## CLI lan-fluxuetarako diseinatua (inolako IDEren mendekotasunik gabe)

Proiektuko modal bakoitzak hiru ekintza praktiko dakartza terminaleko erabiltzaileentzat (AGY CLI, Claude Code, Codex, Gemini CLI): Kopiatu cd komandoa, Kopiatu bidea eta Kopiatu CLI prompta.

Prompt botoiak automatikoki sortzen du testuinguruko enkargu bat proiektuaren izenarekin, indarrean dagoen kontrol-puntuarekin, egiteke dagoen lehen atazarekin, auditoria-abisuekin eta —2.000 hitz gainditzen baditu— historikoa HISTORIC_SESSIONS.md fitxategira trinkotzeko jarraibide zehatzarekin.

## Koordinatzailearen mugikorreko bisorea VPN pribatu bidez (Tailscale Serve + irakurketa hutseko nginx)

Ez jarri inoiz WORKSPACE_DASHBOARD.html Internet publikoan ikusgai (ezta pasahitzarekin ere, ezta tailscale funnel bidez ere). 24/7 nodoan, zerbitzatu aginte-taularen karpeta lokalean irakurketa hutsean (:ro) muntatutako eta 127.0.0.1 helbidera soilik lotutako nginx:alpine edukiontzi batekin.

Ondoren, argitaratu zure sare pribatuaren (tailnet) barruan soilik tailscale serve erabiliz. HTTPS sarbidea izango duzu mugikorretik edo tabletatik routerrean porturik ireki gabe eta kanpoko esposiziorik gabe.

### docker-compose.yml (irakurketa hutseko nginx) + Tailscale Serve

```yaml
# docker-compose.yml (24/7 nodoan)
services:
  coordinator-viewer:
    image: nginx:alpine
    restart: unless-stopped
    ports:
      - "127.0.0.1:8088:80"
    volumes:
      - /lan-eremurako/bidea:/usr/share/nginx/html:ro

# Argitaratu tailnet pribatuaren barruan soilik (inoiz ez funnel):
tailscale serve --bg http://127.0.0.1:8088
```
