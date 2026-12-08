# Glosario de Arquitectura de Workspace IA

> Cada concepto del corpus se explica en dos capas: una definición sencilla en una sola frase (sin jerga) y su papel concreto dentro de la arquitectura. Puedes buscar o filtrar por nivel de lectura y bloque temático.

## IA, Prompts y Contexto

### Agente de escritorio / CLI (🟢 Básico)
- **En 1 frase**: Un asistente de IA que trabaja directamente dentro de las carpetas de tu ordenador (desde la terminal o un editor), no solo en un chat web.
- **En esta arquitectura**: Herramientas como AGY CLI, Claude Code, Codex o Gemini CLI leen archivos locales, editan código y ejecutan scripts. Esta arquitectura ordena las carpetas para que cualquiera de ellos recupere el contexto en segundos.
- **Pilar relacionado:** [Visión general](index.md)

### Ventana de contexto y tokens (🟢 Básico)
- **En 1 frase**: La «memoria de trabajo» limitada que tiene un modelo de IA en cada conversación, medida en fragmentos de texto llamados tokens.
- **En esta arquitectura**: Si cargas archivos de estado demasiado largos, la ventana se llena de ruido, aumenta el coste y el agente pierde precisión (degradación del contexto). Por eso las 3 capas activas tienen techos estrictos de palabras.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Prompt (indicación estructurada) (🟢 Básico)
- **En 1 frase**: La instrucción escrita que das al agente de IA para explicarle qué debe hacer, con qué límites y qué resultado esperas.
- **En esta arquitectura**: En la guía encontrarás prompts copiables en 1 clic para auditar tu equipo en modo lectura, compactar archivos inflados o comprobar versiones. Además, el Coordinador genera automáticamente un prompt CLI con el Checkpoint de cada proyecto.
- **Pilar relacionado:** [Autodiagnóstico y Prompts](diagnostic.md)

### Markdown (.md) (🟢 Básico)
- **En 1 frase**: Un formato de texto plano muy ligero que usa símbolos sencillos (# títulos, - listas, [ ] tareas) y lo leen igual de bien personas y agentes de IA.
- **En esta arquitectura**: Toda la memoria viva de la arquitectura (GEMINI.md, PROFILE.md, PROJECT_STATUS.md e HISTORIC_SESSIONS.md) se guarda en Markdown para no depender de ningún programa propietario y evitar fricción.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Marco MIAE 2.1 (🟢 Básico)
- **En 1 frase**: Estándar educativo creado por Juan José de Haro para declarar con transparencia qué grado de participación ha tenido la IA en una obra o tarea.
- **En esta arquitectura**: En lugar de una etiqueta genérica, esta guía declara el nivel MIAE 2.1 por componentes: Nivel 4 (Cocreación) para arquitectura, código y versión en catalán, y Nivel 5 (Supervisión humana) para las traducciones automáticas.
- **Pilar relacionado:** [Créditos y transparencia](credits.md)

### Agnóstico de herramienta (🔵 Intermedio)
- **En 1 frase**: Diseñado para funcionar igual de bien con cualquier programa o proveedor, sin quedar atado a una única plataforma.
- **En esta arquitectura**: Como la arquitectura se basa en archivos de texto (.md, .json), Git y Python 3 estándar, puedes pasar de AGY CLI a Claude Code, Codex o Gemini CLI sin perder notas ni reconfigurar el workspace.
- **Pilar relacionado:** [Visión general](index.md)

### LLMS.md (índice para agentes) (🔵 Intermedio)
- **En 1 frase**: Un archivo resumen en texto plano colocado en la raíz de una web para que un agente de IA comprenda su estructura de un vistazo.
- **En esta arquitectura**: Cuando pegas un prompt de auditoría o implantación, el agente lee primero LLMS.md y accede directamente a las versiones .md de cada página sin malgastar tokens analizando código HTML visual.
- **Pilar relacionado:** [Visión general](index.md)

### MCP (Model Context Protocol) (🟠 Avanzado)
- **En 1 frase**: Protocolo abierto que permite conectar un agente de IA con herramientas externas, bases de datos o servicios locales de forma segura.
- **En esta arquitectura**: Los archivos de configuración MCP (como mcp_config.json) suelen contener tokens o rutas privadas; por eso la arquitectura los bloquea en Git con .gitignore_global y los sincroniza solo por el canal privado de rclone.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

## Memoria Acotada y Coordinador

### Workspace (espacio de trabajo) (🟢 Básico)
- **En 1 frase**: La carpeta principal de tu ordenador donde conviven ordenadamente todos tus proyectos, notas y scripts.
- **En esta arquitectura**: En esta arquitectura el workspace actúa como un ecosistema unificado: contiene la carpeta central de configuración (workspace-config/), los proyectos con prefijos y los índices generados por el Coordinador.
- **Pilar relacionado:** [Coordinador](coordinador.md)

### Memoria acotada (techo de palabras) (🟢 Básico)
- **En 1 frase**: Poner un límite máximo de tamaño a los archivos que lee el agente al abrir una sesión para que siga siendo rápido y preciso.
- **En esta arquitectura**: Se estructura en 3 capas activas: reglas fijas (~350 palabras), perfil y notas compartidas (<= 400 palabras) y estado vivo del proyecto PROJECT_STATUS.md (<= 2.000 palabras), auditado automáticamente por scan_projects.py.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Checkpoint (punto de control) (🟢 Básico)
- **En 1 frase**: Un párrafo breve al final de cada sesión que resume exactamente dónde dejaste el trabajo y cuál es el siguiente paso.
- **En esta arquitectura**: El Coordinador extrae automáticamente el Checkpoint de cada PROJECT_STATUS.md para mostrarlo en el panel HTML e inyectarlo en el prompt CLI, evitando reexplicar el contexto al agente.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Archivo frío (HISTORIC_SESSIONS.md) (🔵 Intermedio)
- **En 1 frase**: Un archivo histórico donde se guardan las actas antiguas para no perder nada, pero que el agente solo consulta si se lo pides expresamente.
- **En esta arquitectura**: Separar el estado vivo (PROJECT_STATUS.md) del archivo frío (HISTORIC_SESSIONS.md) garantiza 0 tokens consumidos por el histórico al iniciar sesión manteniendo la trazabilidad completa del proyecto.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Rotación lossless (sin pérdida) (🔵 Intermedio)
- **En 1 frase**: Mover información antigua de un archivo activo al archivo histórico sin borrar ni resumir datos importantes.
- **En esta arquitectura**: Cuando un PROJECT_STATUS.md supera las 2.000 palabras, la rotación lossless traslada las actas anteriores y las tareas [x] completadas a HISTORIC_SESSIONS.md. En el caso real documentado, redujo un archivo de 16.000 a 1.705 palabras (-89%).
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Mantenimiento determinista (🔵 Intermedio)
- **En 1 frase**: Un proceso basado en reglas fijas y código previsible que siempre produce el mismo resultado, sin depender de la improvisación de una IA ni gastar tokens.
- **En esta arquitectura**: A diferencia de un «agente del sueño» nocturno que relee conversaciones con IA, scan_projects.py audita de forma determinista palabras, estado Git y tareas pendientes en ~10 segundos a coste cero y bajo supervisión humana.
- **Pilar relacionado:** [Memoria acotada](memoria.md)

### Taxonomía plana por prefijos (🔵 Intermedio)
- **En 1 frase**: Colocar todas las carpetas de proyecto en un solo nivel identificando su ámbito con un prefijo en el nombre (como EDU -, JOC -, NAS - o PERS -).
- **En esta arquitectura**: Evita árboles de subcarpetas profundos que alargan rutas en Windows o complican los scripts, mantiene el orden alfabético natural y permite al Coordinador categorizar cada proyecto automáticamente.
- **Pilar relacionado:** [Coordinador](coordinador.md)

### JSON (WORKSPACE_INDEX.json) (🔵 Intermedio)
- **En 1 frase**: Formato estándar de datos estructurados en pares clave-valor que cualquier script o herramienta informática puede leer fácilmente.
- **En esta arquitectura**: El Coordinador genera WORKSPACE_INDEX.json con las métricas de todos los proyectos, y también lee archivos JSON ligeros como extra-projects.json (carpetas locales fuera de Git) o projects-map.json.
- **Pilar relacionado:** [Coordinador](coordinador.md)

## Git, Doble Canal y Privacidad RGPD

### Git y repositorio (🟢 Básico)
- **En 1 frase**: Sistema de control de versiones que guarda todo el historial de cambios del código y los archivos de texto para sincronizarlos y volver atrás si hace falta.
- **En esta arquitectura**: Forma el Canal A (solo código, perfil, notas y skills hacia GitHub Privado). Nunca se suben datos de alumnado ni secretos, y nunca debe usarse un cliente genérico de nube (Dropbox/OneDrive) sobre carpetas .git.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Commit (🟢 Básico)
- **En 1 frase**: Una «foto» guardada dentro de Git que registra un conjunto concreto de cambios junto con su fecha y una nota explicativa.
- **En esta arquitectura**: El Coordinador analiza los commits de los últimos 14 días de cada proyecto para alimentar la pestaña de Actividad y mostrar el semáforo Git (cambios locales sin guardar o pendientes de subir).
- **Pilar relacionado:** [Coordinador](coordinador.md)

### Archivo .env y claves API (🟢 Básico)
- **En 1 frase**: Archivos de texto ocultos donde se guardan contraseñas, tokens y claves de acceso privadas para que no queden escritas dentro del código fuente.
- **En esta arquitectura**: Si un archivo .env se sube por error a GitHub, las claves quedan comprometidas en el historial. La arquitectura los excluye globalmente en Git y los replica únicamente por el canal privado de rclone.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### RGPD y cortafuegos de datos (🟢 Básico)
- **En 1 frase**: El Reglamento General de Protección de Datos europeo y las barreras técnicas que garantizan que ningún dato personal o de alumnado salga de entornos autorizados.
- **En esta arquitectura**: El cortafuegos RGPD separa físicamente el código (Git) de hojas de cálculo del alumnado (.xlsx, .csv, .db) y secretos (.env), bloqueándolos en origen con .gitignore_global. Además, esta web no usa cookies ni peticiones a terceros.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### .gitignore_global (core.excludesfile) (🔵 Intermedio)
- **En 1 frase**: Una lista global de reglas que prohíbe automáticamente a Git rastrear o subir archivos sensibles en cualquier proyecto del ordenador.
- **En esta arquitectura**: Al configurar core.excludesfile una sola vez en el sistema, ningún descuido en un repositorio nuevo puede provocar la subida accidental de archivos .env, .xlsx, .csv, .db o mcp_config.json a GitHub.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Regla de backup 3-2-1 (🔵 Intermedio)
- **En 1 frase**: Buena práctica universal de copias de seguridad: mantener 3 copias de los datos, en 2 soportes distintos, con al menos 1 copia fuera de casa.
- **En esta arquitectura**: Aquí se cumple combinando los discos de los ordenadores (sobremesa y portátil), un nodo doméstico 24/7 con RAID/snapshots y copias externas versionadas fuera del domicilio (GitHub Privado + nube privada vía rclone).
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### rclone (🔵 Intermedio)
- **En 1 frase**: Herramienta libre y ligera de línea de comandos que copia selectivamente archivos hacia tu nube privada (Google Drive, Nextcloud, WebDAV o S3).
- **En esta arquitectura**: Constituye el Canal B de la arquitectura: mediante rclone-filter.txt solo sincroniza los archivos privados o sensibles (.env, .xlsx, .csv) en ~0,3 segundos, ignorando .git y node_modules para evitar conflictos.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Slug y projects-map.json (🔵 Intermedio)
- **En 1 frase**: Un slug es un nombre simplificado sin tildes ni espacios para direcciones web; el mapa JSON traduce cada slug hacia el nombre real de tu carpeta.
- **En esta arquitectura**: Como GitHub no admite tildes ni espacios en los nombres de repositorio, projects-map.json permite conservar carpetas legibles de forma idéntica en todos los equipos.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Efecto bumerán (🔵 Intermedio)
- **En 1 frase**: Cuando borras una carpeta localmente pero la sincronización automática te la vuelve a descargar del servidor porque sigue constando como activa.
- **En esta arquitectura**: En esta arquitectura ocurre si eliminas un proyecto del disco sin quitarlo antes de projects-map.json: el script lo detecta como ausente y vuelve a clonarlo desde GitHub.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

## Nodo 24/7, Contenedores y Red

### Nodo 24/7 y NAS doméstico (🟢 Básico)
- **En 1 frase**: Un pequeño ordenador o servidor de almacenamiento doméstico (NAS) encendido todo el día que realiza copias automáticas sin que tengas que intervenir.
- **En esta arquitectura**: Es una pieza opcional (Nivel 4). Ejecuta sync-nas.sh cada 15 minutos para mantener una copia local permanente de todos los repositorios y del canal rclone, y puede ser un NAS Synology/QNAP, un Mini-PC o una Raspberry Pi.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Mini-PC y Raspberry Pi (🔵 Intermedio)
- **En 1 frase**: Ordenadores muy compactos y de bajo consumo eléctrico que pueden hacer de servidor doméstico 24/7 por mucho menos coste que un NAS tradicional.
- **En esta arquitectura**: Cualquier Mini-PC Intel N100 o una Raspberry Pi 4/5 con SSD USB/NVMe ejecuta Linux, Git, rclone y Python 3 con un consumo de solo 3 a 12 W, suficiente para gobernar +50 proyectos cada 15 minutos.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Versionado semántico (SemVer y VERSION.json) (🔵 Intermedio)
- **En 1 frase**: Sistema de numeración de versiones en tres cifras (MAJOR.MINOR.PATCH, como 1.2.0) que indica al instante si un cambio corrige, añade funciones o rompe compatibilidad.
- **En esta arquitectura**: Esta guía publica la versión actual en VERSION.json para que tu agente compare tu instalación local con la última versión publicada y proponga actualizaciones seguras sin sobrescribir tus notas.
- **Pilar relacionado:** [Novedades](novetats.md)

### Client ID OAuth propio (🟠 Avanzado)
- **En 1 frase**: Una credencial gratuita creada en tu cuenta de Google Cloud para que rclone conecte directamente con tu Google Drive sin depender de una clave compartida.
- **En esta arquitectura**: El client_id genérico compartido de rclone para Google Drive se retira en 2026. Crear una app OAuth propia (en modo Producción) o usar Nextcloud/WebDAV/S3 garantiza estabilidad y control total de acceso.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### RAID (redundancia de discos) (🟠 Avanzado)
- **En 1 frase**: Sistema que combina dos o más discos duros en un servidor para que, si un disco falla físicamente, los datos sigan intactos en el otro.
- **En esta arquitectura**: El RAID protege contra averías de hardware en el nodo 24/7, pero no sustituye las copias externas (offsite) ni los snapshots porque un borrado accidental se replica al instante en todos los discos del RAID.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Snapshots inmutables (Btrfs / ZFS) (🟠 Avanzado)
- **En 1 frase**: Instantáneas de solo lectura del disco que te permiten viajar atrás en el tiempo y recuperar archivos de horas o días anteriores en segundos.
- **En esta arquitectura**: Los sistemas de archivos Btrfs y ZFS crean snapshots sin duplicar todo el espacio en disco. Son la defensa definitiva frente a borrados accidentales o ataques de ransomware en el nodo doméstico 24/7.
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### Docker y contenedor (🟠 Avanzado)
- **En 1 frase**: Una «caja aislada» de software que empaqueta un servicio con todo lo necesario para funcionar igual en cualquier servidor Linux.
- **En esta arquitectura**: En el Nivel 4 se usa para ejecutar de forma limpia y repetible los procesos automáticos del nodo 24/7 (y, en la hoja de ruta, un visor web nginx de solo lectura del Coordinador).
- **Pilar relacionado:** [Backup 3-2-1 y RGPD](sincronitzacio.md)

### VPN privada (Tailscale) (🟠 Avanzado)
- **En 1 frase**: Un túnel cifrado privado que conecta tu móvil y tus ordenadores con el servidor de casa como si estuvieran en la misma red local, sin abrir puertos a Internet.
- **En esta arquitectura**: Permite consultar el panel WORKSPACE_DASHBOARD.html desde el móvil de forma segura cuando estás fuera de casa sin exponer nunca ningún dato del workspace a la red pública.
- **Pilar relacionado:** [Evolución y madurez](maduresa.md)

