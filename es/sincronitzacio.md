# Sincronización Híbrida, Backup 3-2-1 y Blindaje RGPD

> Sincronizar carpetas de código con clientes genéricos de nube (Dropbox, Drive Desktop, Synology Drive) acaba corrompiendo repositorios Git. Y subir hojas de alumnado o .env a GitHub es inaceptable. La solución es separar físicamente ambos canales.

## Cómo se cumple la regla 3-2-1

- **3+ COPIAS · Sobremesa, Portátil, Nodo 24/7 y Nube**: Ningún equipo individual es un punto único de fallo. Un portátil perdido o averiado se recupera clonando el mapa de repositorios y descargando el canal privado.
- **2 SOPORTES · Local (NVMe/RAID Btrfs) + Externo**: Discos locales de los ordenadores y RAID del servidor doméstico combinados con almacenamiento externo versionado (GitHub Privado + Nube rclone).
- **1 FUERA DE CASA · Copia offsite versionada**: Git conserva todo el historial de código y memoria fuera del domicilio; rclone replica los secretos y archivos sensibles en la nube privada elegida.

## Opciones de hardware para el Nodo 24/7 (no hace falta un NAS caro)

En mi entorno en producción utilizo un NAS doméstico Synology con Docker y snapshots Btrfs, pero el script sync-nas.sh solo necesita Linux, Git, rclone, jq y Python 3. Puedes replicarlo con cualquiera de estas opciones:

| Opción de hardware | Consumo / Coste orientativo | Puntos fuertes | Cuándo elegirla |
| --- | --- | --- | --- |
| NAS doméstico (Synology, QNAP, UGREEN, TrueNAS) | ~15–25 W · Coste medio-alto | RAID redundante, snapshots Btrfs/ZFS nativos, Docker integrado y gestión visual. | Si ya tienes un NAS en casa o quieres almacenamiento familiar centralizado (caso real del autor). |
| Mini-PC bajo consumo (Intel N100 / NUC + Linux o Proxmox) | ~6–12 W · ~150–250 € | Muy potente para Docker, servicios locales y ZFS/Btrfs, silencioso y ampliable. | Mejor relación potencia/precio si montas un servidor doméstico desde cero. |
| Raspberry Pi 4 / 5 con SSD USB o NVMe | ~3–6 W · ~80–130 € | Consumo mínimo 24/7, suficiente de sobra para Git + rclone + Coordinador cada 15 min. | Opción más económica y compacta para tener copia desatendida continua. |
| Sin servidor 24/7 (solo PC + Portátil) | 0 € extra | Cero mantenimiento de servidor: el script en 1 clic sincroniza al cambiar de equipo. | Ideal en el Nivel 3 si ya tienes suficiente seguridad con PC + Portátil + GitHub + Nube. |

## 7 lecciones y garantías de seguridad en producción

### Nunca clientes de carpeta sobre .git

Synology Drive, OneDrive o Google Drive Desktop generan conflictos de bloqueo (.git/index.lock) y duplican miles de archivos de node_modules. La ejecución manual en 1 clic en los ordenadores Windows + ciclo cada 15 min en el nodo 24/7 evita bloqueos mientras trabajas.

### Preservar nombres reales con tildes y espacios (projects-map.json)

Los slugs de GitHub no admiten tildes ni espacios. Un archivo JSON central mapea cada URL de repositorio hacia el nombre real de carpeta en todos los equipos, conciliando automáticamente los cambios de nombre.

### Evitar el «efecto bumerán» al borrar proyectos

Si borras una carpeta local sin quitarla de projects-map.json, la siguiente sincronización volverá a clonarla automáticamente desde GitHub. Hay que desvincularla primero del mapa.

### Aviso crítico 2026: Client ID OAuth propio en rclone

El client_id compartido de Google Drive en rclone se retira en 2026. Conviene crear una app OAuth propia (gratuita) en Google Cloud Console en modo Producción, o bien usar Nextcloud/WebDAV/S3 privado como destino de rclone.

### Repositorios públicos sin exponer notas internas (_privada/PROJECT_STATUS.md)

Cuando publicas un proyecto en GitHub Pages, quizá no quieras exponer la hoja de ruta interna ni el histórico de sesiones. Guardando el estado dentro de _privada/PROJECT_STATUS.md (ignorado globalmente por Git e incluido en rclone-filter.txt), el repositorio público queda limpio y scan_projects.py sigue indexando el proyecto con normalidad.

### Cifrado cliente con rclone crypt y excepciones locales (!dades_exemple.csv)

Un rclone copy simple sobre una nube comercial depende del cifrado del proveedor. Para datos escolares (RGPD) o secretos, envuelve el remoto con rclone crypt (cloud_crypt:) para que contenido y nombres de archivo salgan cifrados de tu equipo (y guarda rclone.conf + claves en un gestor de contraseñas). Si un proyecto necesita subir un CSV de muestra no sensible a Git, añade !dades_exemple.csv en el .gitignore local del proyecto, que tiene prioridad sobre la lista global.

### Borrado definitivo RGPD y cambios simultáneos (copy --update vs bisync)

Los scripts usan rclone copy --update por defecto para que una carpeta vacía nunca borre la nube por error. Esto exige dos precauciones: sincronizar antes de editar el mismo archivo sensible en un segundo equipo (se conserva la fecha más reciente) y usar -Mode purge -PurgeRelativePath (o rclone deletefile + borrado en cada equipo) para suprimir definitivamente datos personales sin efecto bumerán. Quien necesite propagación automática de borrados y gestión de conflictos puede optar por rclone bisync.

