# Sinkronizazio Hibridoa, 3-2-1 Babeskopia eta DBEO Blindajea

> Kode-karpetak hodeiko bezero generikoekin sinkronizatzeak (Dropbox, Drive Desktop, Synology Drive) Git biltegiak hondatzen amaitzen du. Eta ikasleen orriak edo .env fitxategiak GitHubera igotzea onartezina da. Irtenbidea bi kanalak fisikoki bereiztea da.

## Nola betetzen den 3-2-1 araua

- **3+ KOPIA · Mahaigainekoa, Eramangarria, 24/7 Nodoa eta Hodeia**: Ekipo bakar bat ere ez da hutsegite-puntu bakarra. Galdutako edo hondatutako eramangarri bat biltegien mapa klonatuz eta kanal pribatua jaitsiz berreskuratzen da.
- **2 EUSKARRI · Lokala (NVMe/RAID Btrfs) + Kanpokoa**: Ordenagailuen disko lokalak eta etxeko zerbitzariaren RAIDa kanpoko biltegiratze bertsionatuarekin konbinatuta (GitHub Pribatua + rclone Hodeia).
- **1 ETXETIK KANPO · Offsite kopia bertsionatua**: Gitek kodearen eta memoriaren historia osoa gordetzen du etxetik kanpo; rclone-k sekretuak eta fitxategi sentikorrak aukeratutako hodei pribatura erreplikatzen ditu.

## 24/7 Nodorako hardware-aukerak (ez da NAS garestirik behar)

Nire ekoizpen-ingurunean Docker eta Btrfs snapshotak dituen Synology etxeko NAS bat erabiltzen dut, baina sync-nas.sh scriptak Linux, Git, rclone, jq eta Python 3 soilik behar ditu. Aukera hauetako edozeinekin erreplika dezakezu:

| Hardware-aukera | Kontsumoa / Gutxi gorabeherako kostua | Indarguneak | Noiz aukeratu |
| --- | --- | --- | --- |
| Etxeko NASa (Synology, QNAP, UGREEN, TrueNAS) | ~15–25 W · Kostu ertain-altua | RAID erredundantea, Btrfs/ZFS snapshot natiboak, Docker integratua eta kudeaketa bisuala. | Etxean jada NAS bat baduzu edo familiako biltegiratze zentralizatua nahi baduzu (egilearen kasu erreala). |
| Kontsumo baxuko Mini-PCa (Intel N100 / NUC + Linux edo Proxmox) | ~6–12 W · ~150–250 € | Oso ahaltsua Docker, zerbitzu lokal eta ZFS/Btrfs-erako, isila eta handigarria. | Potentzia/prezio harreman onena etxeko zerbitzari bat hutsetik muntatzen baduzu. |
| Raspberry Pi 4 / 5 USB edo NVMe SSDarekin | ~3–6 W · ~80–130 € | 24/7 gutxieneko kontsumoa, nahikoa eta sobera Git + rclone + Koordinatzailerako 15 minuturo. | Aukerarik merkeena eta trinkoena zaintzarik gabeko kopia jarraitua izateko. |
| 24/7 zerbitzaririk gabe (PC + Eramangarria soilik) | 0 € gehigarri | Zero zerbitzari-mantentze: klik bakarreko scriptak ekipoz aldatzean sinkronizatzen du. | Ezin hobea 3. mailan, PC + Eramangarria + GitHub + Hodeiarekin nahikoa segurtasun baduzu. |

## Ekoizpenean ikasitako 7 ikasgai eta segurtasun-berme

### Inoiz ez karpeta-bezerorik .git gainean

Synology Drive, OneDrive edo Google Drive Desktop bezeroek blokeo-gatazkak (.git/index.lock) sortzen dituzte eta node_modules karpetako milaka fitxategi bikoizten dituzte. Windows ordenagailuetan klik bakarreko eskuzko exekuzioak + 24/7 nodoan 15 minuturoko zikloak lanean ari zaren bitartean blokeoak saihesten dituzte.

### Azentudun eta zuriunedun benetako izenak gordetzea (projects-map.json)

GitHubeko slug-ek ez dute azenturik ez zuriunerik onartzen. JSON fitxategi zentral batek biltegi-URL bakoitza ekipo guztietako benetako karpeta-izenarekin lotzen du, izen-aldaketak automatikoki bateratuz.

### Proiektuak ezabatzean «bumerang efektua» saihestea

Karpeta lokal bat projects-map.json fitxategitik kendu gabe ezabatzen baduzu, hurrengo sinkronizazioak automatikoki klonatuko du berriro GitHubetik. Lehenik mapatik deskonektatu behar da.

### 2026ko abisu kritikoa: OAuth Client ID propioa rclone-n

rclone-ko Google Drive-ren client_id partekatua 2026an kenduko da. Google Cloud Console-n norberaren OAuth aplikazio bat sortu behar da (doakoa) Ekoizpen moduan, edo bestela Nextcloud/WebDAV/S3 pribatu bat erabili rclone-ren helmuga gisa.

### Biltegi publikoak barne-oharrak agerian utzi gabe (_privada/PROJECT_STATUS.md)

Proiektu bat GitHub Pages-en argitaratzen duzunean, agian ez duzu barneko ibilbide-orria edo saioen historikoa publiko egin nahi. Egoera _privada/PROJECT_STATUS.md barruan gordez (Gitek globalki baztertua eta rclone-filter.txt fitxategian sartua), biltegi publikoa garbi geratzen da eta scan_projects.py scriptak proiektua normaltasunez indexatzen jarraitzen du.

### Bezero-aldeko zifratzea rclone crypt-ekin eta salbuespen lokalak (!dades_exemple.csv)

Hodei komertzial batean rclone copy soil bat egitea hornitzailearen zifratzearen menpe dago. Ikastetxeko datu sentikorretarako (DBEO) edo sekretuetarako, bildu urruneko biltegia rclone crypt-ekin (cloud_crypt:) edukia eta fitxategi-izenak zure ekipotik zifratuta atera daitezen (eta gorde rclone.conf + gakoak pasahitz-kudeatzaile batean). Proiektu batek sentikorra ez den CSV lagin bat Gitera igo behar badu, gehitu !dades_exemple.csv proiektuko .gitignore lokalean, zerrenda globalaren gainetik lehentasuna baitu.

### DBEO behin betiko ezabatzea eta aldibereko aldaketak (copy --update vs bisync)

Scriptek rclone copy --update erabiltzen dute lehenespenez, karpeta huts batek hodeia nahigabe ez ezabatzeko. Horrek bi neurri eskatzen ditu: sinkronizatzea bigarren ekipo batean fitxategi sentikor bera editatu aurretik (data berriena gordetzen da) eta -Mode purge -PurgeRelativePath (edo rclone deletefile + ekipo bakoitzean ezabatzea) erabiltzea datu pertsonalak bumerang efekturik gabe behin betiko ezabatzeko. Ezabatzeen hedapen automatikoa eta gatazken kudeaketa nahi duenak rclone bisync balora dezake.

