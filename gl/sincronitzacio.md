# Sincronización Híbrida, Backup 3-2-1 e Blindaxe RGPD

> Sincronizar cartafois de código con clientes xenéricos de nube (Dropbox, Drive Desktop, Synology Drive) acaba corrompendo repositorios Git. E subir follas de alumnado ou .env a GitHub é inaceptable. A solución é separar fisicamente as dúas canles.

## Como se cumpre a regra 3-2-1

- **3+ COPIAS · Sobremesa, Portátil, Nodo 24/7 e Nube**: Ningún equipo individual é un punto único de fallo. Un portátil perdido ou avariado recupérase clonando o mapa de repositorios e baixando a canle privada.
- **2 SOPORTES · Local (NVMe/RAID Btrfs) + Externo**: Discos locais dos ordenadores e RAID do servidor doméstico combinados con almacenamento externo versionado (GitHub Privado + Nube rclone).
- **1 FÓRA DA CASA · Copia offsite versionada**: Git conserva todo o historial de código e memoria fóra do domicilio; rclone replica os segredos e ficheiros sensibles na nube privada escollida.

## Opcións de hardware para o Nodo 24/7 (non fai falta un NAS caro)

Na miña contorna en produción utilizo un NAS doméstico Synology con Docker e snapshots Btrfs, pero o script sync-nas.sh só precisa Linux, Git, rclone, jq e Python 3. Podes replicalo con calquera destas opcións:

| Opción de hardware | Consumo / Custo orientativo | Puntos fortes | Cando escollela |
| --- | --- | --- | --- |
| NAS doméstico (Synology, QNAP, UGREEN, TrueNAS) | ~15–25 W · Custo medio-alto | RAID redundante, snapshots Btrfs/ZFS nativos, Docker integrado e xestión visual. | Se xa tes un NAS na casa ou queres almacenamento familiar centralizado (caso real do autor). |
| Mini-PC baixo consumo (Intel N100 / NUC + Linux ou Proxmox) | ~6–12 W · ~150–250 € | Moi potente para Docker, servizos locais e ZFS/Btrfs, silencioso e ampliable. | Mellor relación potencia/prezo se montas un servidor doméstico desde cero. |
| Raspberry Pi 4 / 5 con SSD USB ou NVMe | ~3–6 W · ~80–130 € | Consumo mínimo 24/7, suficiente de sobra para Git + rclone + Coordinador cada 15 min. | Opción máis económica e compacta para ter copia desatendida continua. |
| Sen servidor 24/7 (só PC + Portátil) | 0 € extra | Cero mantemento de servidor: o script en 1 clic sincroniza ao cambiar de equipo. | Ideal no Nivel 3 se xa tes seguridade abonda con PC + Portátil + GitHub + Nube. |

## 7 leccións e garantías de seguridade en produción

### Nunca clientes de cartafol sobre .git

Synology Drive, OneDrive ou Google Drive Desktop xeran conflitos de bloqueo (.git/index.lock) e duplican miles de ficheiros de node_modules. A execución manual en 1 clic nos ordenadores Windows + ciclo cada 15 min no nodo 24/7 evita bloqueos mentres traballas.

### Preservar nomes reais con acentos e espazos (projects-map.json)

Os slugs de GitHub non admiten acentos nin espazos. Un ficheiro JSON central mapea cada URL de repositorio cara ao nome real de cartafol en todos os equipos, conciliando automaticamente cambios de nome.

### Evitar o «efecto búmerang» ao borrar proxectos

Se borras un cartafol local sen quitalo de projects-map.json, a seguinte sincronización volverao clonar automaticamente desde GitHub. Cómpre desvinculalo primeiro do mapa.

### Aviso crítico 2026: Client ID OAuth propio en rclone

O client_id compartido de Google Drive en rclone retírase en 2026. Cómpre crear unha app OAuth propia (gratuíta) en Google Cloud Console en modo Produción, ou ben empregar Nextcloud/WebDAV/S3 privado como destino de rclone.

### Repositorios públicos sen expoñer notas internas (_privada/PROJECT_STATUS.md)

Cando publicas un proxecto en GitHub Pages, quizais non queiras expoñer a folla de ruta interna nin o histórico de sesións. Gardando o estado dentro de _privada/PROJECT_STATUS.md (ignorado globalmente por Git e incluído en rclone-filter.txt), o repositorio público queda limpo e scan_projects.py segue indexando o proxecto con normalidade.

### Cifrado cliente con rclone crypt e excepcións locais (!dades_exemple.csv)

Un rclone copy simple sobre unha nube comercial depende do cifrado do provedor. Para datos escolares (RGPD) ou segredos, envolve o remoto con rclone crypt (cloud_crypt:) para que contido e nomes de ficheiro saian cifrados do teu equipo (e garda rclone.conf + chaves nun xestor de contrasinais). Se un proxecto precisa subir un CSV de mostra non sensible a Git, engade !dades_exemple.csv no .gitignore local do proxecto, que ten prioridade sobre a lista global.

### Borrado definitivo RGPD e cambios simultáneos (copy --update vs bisync)

Os scripts usan rclone copy --update por defecto para que un cartafol baleiro nunca borre a nube por erro. Isto esixe dúas precaucións: sincronizar antes de editar o mesmo ficheiro sensible nun segundo equipo (consérvase a data máis recente) e usar -Mode purge -PurgeRelativePath (ou rclone deletefile + borrado en cada equipo) para suprimir definitivamente datos persoais sen efecto búmerang. Quen precise propagación automática de borrados e xestión de conflitos pode optar por rclone bisync.

