# Sincronització Híbrida, Backup 3-2-1 i Blindatge RGPD

> Sincronitzar carpetes de codi amb clients genèrics de núvol (Dropbox, Drive Desktop, Synology Drive) acaba corrompent repositoris Git. I pujar fulls d'alumnat o .env a GitHub és inacceptable. La solució és separar físicament els dos canals.

## Com es compleix la regla 3-2-1

- **3+ CÒPIES · Sobretaula, Portàtil, Node 24/7 i Núvol**: Cap equip individual és un punt únic de fallada. Un portàtil perdut o avariat es recupera clonant el mapa de repositoris i baixant el canal privat.
- **2 SUPORTS · Local (NVMe/RAID Btrfs) + Extern**: Discos locals dels ordinadors i RAID del servidor domèstic combinats amb emmagatzematge extern versionat (GitHub Privat + Núvol rclone).
- **1 FORA DE CASA · Còpia offsite versionada**: Git conserva tot l'historial de codi i memòria fora del domicili; rclone replica els secrets i fitxers sensibles al núvol privat triat.

## Opcions de maquinari per al Node 24/7 (no cal un NAS car)

En el meu entorn en producció utilitzo un NAS domèstic Synology amb Docker i snapshots Btrfs, però el script sync-nas.sh només necessita Linux, Git, rclone, jq i Python 3. Pots replicar-lo amb qualsevol d'aquestes opcions:

| Opció de maquinari | Consum / Cost orientatiu | Punts forts | Quan triar-la |
| --- | --- | --- | --- |
| NAS domèstic (Synology, QNAP, UGREEN, TrueNAS) | ~15–25 W · Cost mitjà-alt | RAID redundant, snapshots Btrfs/ZFS natius, Docker integrat i gestió visual. | Si ja tens un NAS a casa o vols emmagatzematge familiar centralitzat (cas real de l'autor). |
| Mini-PC baix consum (Intel N100 / NUC + Linux o Proxmox) | ~6–12 W · ~150–250 € | Molt potent per a Docker, serveis locals i ZFS/Btrfs, silenciós i ampliable. | Millor relació potència/preu si muntes un servidor domèstic des de zero. |
| Raspberry Pi 4 / 5 amb SSD USB o NVMe | ~3–6 W · ~80–130 € | Consum mínim 24/7, suficient de sobres per a Git + rclone + Coordinador cada 15 min. | Opció més econòmica i compacta per tenir còpia desatesa contínua. |
| Sense servidor 24/7 (només PC + Portàtil) | 0 € extra | Zero manteniment de servidor: el script 1-clic sincronitza en canviar d'equip. | Ideal al Nivell 3 si ja tens prou seguretat amb PC + Portàtil + GitHub + Núvol. |

## 7 lliçons i garanties de seguretat en producció

### Mai clients de carpeta sobre .git

Synology Drive, OneDrive o Google Drive Desktop generen conflictes de bloqueig (.git/index.lock) i dupliquen milers de fitxers de node_modules. L'execució manual d'1 clic als ordinadors Windows + cicle cada 15 min al node 24/7 evita bloquejos mentre treballes.

### Preservar noms reals amb accents i espais (projects-map.json)

Els slugs de GitHub no admeten accents ni espais. Un fitxer JSON central mapeja cada URL de repositori cap al nom real de carpeta en tots els equips, conciliant automàticament canvis de nom.

### Evitar l'«efecte bumerang» en esborrar projectes

Si esborres una carpeta local sense treure-la de projects-map.json, la següent sincronització la tornarà a clonar automàticament des de GitHub. Cal desvincular-la primer del mapa.

### Avís crític 2026: Client ID OAuth propi a rclone

El client_id compartit de Google Drive a rclone es retira el 2026. Cal crear una app OAuth pròpia (gratuïta) a Google Cloud Console en mode Producció, o bé fer servir Nextcloud/WebDAV/S3 privat com a destí de rclone.

### Repositoris públics sense exposar notes internes (_privada/PROJECT_STATUS.md)

Quan publiques un projecte a GitHub Pages, potser no vols exposar el full de ruta intern ni l'històric de sessions. Desant l'estat dins _privada/PROJECT_STATUS.md (ignorat globalment per Git i inclòs a rclone-filter.txt), el repositori públic queda net i scan_projects.py continua indexant el projecte amb normalitat.

### Xifrat client-side amb rclone crypt i excepcions locals (!dades_exemple.csv)

Un rclone copy simple sobre un núvol comercial depèn del xifrat del proveïdor. Per a dades escolars (RGPD) o secrets, envolta el remot amb rclone crypt (cloud_crypt:) perquè contingut i noms de fitxer surtin xifrats del teu equip (i desa rclone.conf + claus en un gestor de contrasenyes). Si un projecte necessita pujar un CSV de mostra no sensible a Git, afegeix !dades_exemple.csv al .gitignore local del projecte, que té prioritat sobre la llista global.

### Esborrat definitiu RGPD i canvis simultanis (copy --update vs bisync)

Els scripts usen rclone copy --update per defecte perquè una carpeta buida mai no esborri el núvol per error. Això exigeix dues precaucions: sincronitzar abans d'editar el mateix fitxer sensible en un segon equip (es conserva la data més recent) i usar el mode -Mode purge -PurgeRelativePath (o rclone deletefile + esborrat a cada equip) per suprimir definitivament dades personals sense efecte bumerang. Qui vulgui propagació automàtica d'esborrats i detecció de conflictes pot adoptar rclone bisync.

