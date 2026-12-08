# Glosario de Arquitectura de Workspace IA

> Cada concepto do corpus explícase en dúas capas: unha definición sinxela nunha soa frase (sen xerga) e o seu papel concreto dentro da arquitectura. Podes buscar ou filtrar por nivel de lectura e bloque temático.

## IA, Prompts e Contexto

### Axente de escritorio / CLI (🟢 Básico)
- **Nunha frase**: Un asistente de IA que traballa directamente dentro dos cartafoles do teu ordenador (desde a terminal ou un editor), non só nun chat web.
- **Nesta arquitectura**: Ferramentas como AGY CLI, Claude Code, Codex ou Gemini CLI len ficheiros locais, editan código e executan scripts. Esta arquitectura ordena os cartafoles para que calquera deles recupere o contexto en segundos.
- **Piar relacionado:** [Visión xeral](index.md)

### Xanela de contexto e tokens (🟢 Básico)
- **Nunha frase**: A «memoria de traballo» limitada que ten un modelo de IA en cada conversa, medida en fragmentos de texto chamados tokens.
- **Nesta arquitectura**: Se cargas ficheiros de estado demasiado longos, a xanela énchese de ruído, aumenta o custo e o axente perde precisión (degradación do contexto). Por iso as 3 capas activas teñen teitos estritos de palabras.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Prompt (indicación estruturada) (🟢 Básico)
- **Nunha frase**: A instrución escrita que lle das ao axente de IA para explicarlle que debe facer, con que límites e que resultado esperas.
- **Nesta arquitectura**: Na guía atoparás prompts copiables nun clic para auditar o teu equipo en modo lectura, compactar ficheiros inflados ou comprobar versións. Ademais, o Coordinador xera automaticamente un prompt CLI co Checkpoint de cada proxecto.
- **Piar relacionado:** [Autodiagnose e Prompts](diagnostic.md)

### Markdown (.md) (🟢 Básico)
- **Nunha frase**: Un formato de texto plano moi lixeiro que usa símbolos sinxelos (# títulos, - listas, [ ] tarefas) e o len igual de ben persoas e axentes de IA.
- **Nesta arquitectura**: Toda a memoria viva da arquitectura (GEMINI.md, PROFILE.md, PROJECT_STATUS.md e HISTORIC_SESSIONS.md) gárdase en Markdown para non depender de ningún programa propietario.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Marco MIAE 2.1 (🟢 Básico)
- **Nunha frase**: Estándar educativo creado por Juan José de Haro para declarar con transparencia que grao de participación tivo a IA nunha obra ou tarefa.
- **Nesta arquitectura**: En lugar dunha etiqueta xenérica, esta guía declara o nivel MIAE 2.1 por compoñentes: Nivel 4 (Cocreación) para arquitectura, código e versión en catalán, e Nivel 5 (Supervisión humana) para as traducións automáticas.
- **Piar relacionado:** [Créditos e transparencia](credits.md)

### Agnóstico de ferramenta (🔵 Intermedio)
- **Nunha frase**: Deseñado para funcionar igual de ben con calquera programa ou provedor, sen quedar atado a unha única plataforma.
- **Nesta arquitectura**: Como a arquitectura se basea en ficheiros de texto (.md, .json), Git e Python 3 estándar, podes saltar de AGY CLI a Claude Code, Codex ou Gemini CLI sen perder notas nin reconfigurar o workspace.
- **Piar relacionado:** [Visión xeral](index.md)

### LLMS.md (índice para axentes) (🔵 Intermedio)
- **Nunha frase**: Un ficheiro resumo en texto plano colocado na raíz dunha web para que un axente de IA comprenda a súa estrutura dunha ollada.
- **Nesta arquitectura**: Cando pegas un prompt de auditoría ou implantación, o axente le primeiro LLMS.md e accede directamente ás versións .md de cada páxina sen malgastar tokens analizando código HTML visual.
- **Piar relacionado:** [Visión xeral](index.md)

### MCP (Model Context Protocol) (🟠 Avanzado)
- **Nunha frase**: Protocolo aberto que permite conectar un axente de IA con ferramentas externas, bases de datos ou servizos locais de forma segura.
- **Nesta arquitectura**: Os ficheiros de configuración MCP (como mcp_config.json) adoitan conter tokens ou rutas privadas; por iso a arquitectura bloquéaos en Git con .gitignore_global e sincronízaos só pola canle privada de rclone.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

## Memoria Acoutada e Coordinador

### Workspace (espazo de traballo) (🟢 Básico)
- **Nunha frase**: O cartafol principal do teu ordenador onde conviven ordenadamente todos os teus proxectos, notas e scripts.
- **Nesta arquitectura**: Nesta arquitectura o workspace actúa como un ecosistema unificado: contén o cartafol central de configuración (workspace-config/), os proxectos con prefixos e os índices xerados polo Coordinador.
- **Piar relacionado:** [Coordinador](coordinador.md)

### Memoria acoutada (teito de palabras) (🟢 Básico)
- **Nunha frase**: Poñer un límite máximo de tamaño aos ficheiros que le o axente ao abrir unha sesión para que siga sendo rápido e preciso.
- **Nesta arquitectura**: Estrutúrase en 3 capas activas: regras fixas (~350 palabras), perfil e notas compartidas (<= 400 palabras) e estado vivo do proxecto PROJECT_STATUS.md (<= 2.000 palabras), auditado automaticamente por scan_projects.py.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Checkpoint (punto de control) (🟢 Básico)
- **Nunha frase**: Un parágrafo breve ao final de cada sesión que resume exactamente onde deixaches o traballo e cal é o paso seguinte.
- **Nesta arquitectura**: O Coordinador extrae automaticamente o Checkpoint de cada PROJECT_STATUS.md para mostralo no panel HTML e inxectalo no prompt CLI, evitando reexplicar o contexto ao axente.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Arquivo frío (HISTORIC_SESSIONS.md) (🔵 Intermedio)
- **Nunha frase**: Un ficheiro histórico onde se gardan as actas antigas para non perder nada, pero que o axente só consulta se llo pides expresamente.
- **Nesta arquitectura**: Separar o estado vivo (PROJECT_STATUS.md) do arquivo frío (HISTORIC_SESSIONS.md) garante 0 tokens consumidos polo histórico ao iniciar sesión mantendo a trazabilidade completa do proxecto.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Rotación lossless (sen perda) (🔵 Intermedio)
- **Nunha frase**: Mover información antiga dun ficheiro activo ao arquivo histórico sen borrar nin resumir datos importantes.
- **Nesta arquitectura**: Cando un PROJECT_STATUS.md supera as 2.000 palabras, a rotación lossless traslada as actas anteriores e as tarefas [x] completadas a HISTORIC_SESSIONS.md. No caso real documentado, reduciu un ficheiro de 16.000 a 1.705 palabras (-89%).
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Mantemento determinista (🔵 Intermedio)
- **Nunha frase**: Un proceso baseado en regras fixas e código previsible que sempre produce o mesmo resultado, sen depender da improvisación dunha IA nin gastar tokens.
- **Nesta arquitectura**: A diferenza dun «axente do sono» nocturno que rele conversas con IA, scan_projects.py audita de forma determinista palabras, estado Git e tarefas pendentes en ~10 segundos a custo cero e baixo supervisión humana.
- **Piar relacionado:** [Memoria acoutada](memoria.md)

### Taxonomía plana por prefixos (🔵 Intermedio)
- **Nunha frase**: Colocar todos os cartafoles de proxecto nun só nivel identificando o seu ámbito cun prefixo no nome (como EDU -, JOC -, NAS - ou PERS -).
- **Nesta arquitectura**: Evita árbores de subcartafoles profundos que alongan rutas en Windows ou complican os scripts, mantén a orde alfabética natural e permite ao Coordinador categorizar cada proxecto automaticamente.
- **Piar relacionado:** [Coordinador](coordinador.md)

### JSON (WORKSPACE_INDEX.json) (🔵 Intermedio)
- **Nunha frase**: Formato estándar de datos estruturados en pares clave-valor que calquera script ou ferramenta informática pode ler facilmente.
- **Nesta arquitectura**: O Coordinador xera WORKSPACE_INDEX.json coas métricas de todos os proxectos, e tamén le ficheiros JSON lixeiros como extra-projects.json (cartafoles locais fóra de Git) ou projects-map.json.
- **Piar relacionado:** [Coordinador](coordinador.md)

## Git, Dobre Canle e Privacidade RGPD

### Git e repositorio (🟢 Básico)
- **Nunha frase**: Sistema de control de versións que garda todo o historial de cambios do código e dos ficheiros de texto para sincronizalos e volver atrás se cómpre.
- **Nesta arquitectura**: Forma a Canle A (só código, perfil, notas e skills cara a GitHub Privado). Nunca se soben datos de alumnado nin segredos, e nunca se debe usar un cliente xenérico de nube (Dropbox/OneDrive) sobre cartafoles .git.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Commit (🟢 Básico)
- **Nunha frase**: Unha «foto» gardada dentro de Git que rexistra un conxunto concreto de cambios xunto coa súa data e unha nota explicativa.
- **Nesta arquitectura**: O Coordinador analiza os commits dos últimos 14 días de cada proxecto para alimentar a lapela de Actividade e mostrar o semáforo Git (cambios locais sen gardar ou pendentes de subir).
- **Piar relacionado:** [Coordinador](coordinador.md)

### Ficheiro .env e claves API (🟢 Básico)
- **Nunha frase**: Ficheiros de texto ocultos onde se gardan contrasinais, tokens e claves de acceso privadas para que non queden escritas dentro do código fonte.
- **Nesta arquitectura**: Se un ficheiro .env se sobe por erro a GitHub, as claves quedan comprometidas no historial. A arquitectura exclúeos globalmente en Git e replícaos unicamente pola canle privada de rclone.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### RGPD e devasa de datos (🟢 Básico)
- **Nunha frase**: O Regulamento Xeral de Protección de Datos europeo e as barreiras técnicas que garanten que ningún dato persoal ou de alumnado saia de contornas autorizadas.
- **Nesta arquitectura**: A devasa RGPD separa fisicamente o código (Git) de follas de cálculo do alumnado (.xlsx, .csv, .db) e segredos (.env), bloqueándoos na orixe con .gitignore_global. Ademais, esta web non usa cookies nin peticións a terceiros.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### .gitignore_global (core.excludesfile) (🔵 Intermedio)
- **Nunha frase**: Unha lista global de regras que prohibe automaticamente a Git rastrexar ou subir ficheiros sensibles en calquera proxecto do ordenador.
- **Nesta arquitectura**: Ao configurar core.excludesfile unha soa vez no sistema, ningún esquecemento nun repositorio novo pode provocar a subida accidental de ficheiros .env, .xlsx, .csv, .db ou mcp_config.json a GitHub.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Regra de backup 3-2-1 (🔵 Intermedio)
- **Nunha frase**: Boa práctica universal de copias de seguridade: manter 3 copias dos datos, en 2 soportes distintos, con polo menos 1 copia fóra da casa.
- **Nesta arquitectura**: Aquí cúmprese combinando os discos dos ordenadores (sobremesa e portátil), un nodo doméstico 24/7 con RAID/snapshots e copias externas versionadas fóra do domicilio (GitHub Privado + nube privada vía rclone).
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### rclone (🔵 Intermedio)
- **Nunha frase**: Ferramenta libre e lixeira de liña de ordes que copia selectivamente ficheiros cara á túa nube privada (Google Drive, Nextcloud, WebDAV ou S3).
- **Nesta arquitectura**: Constitúe a Canle B da arquitectura: mediante rclone-filter.txt só sincroniza os ficheiros privados ou sensibles (.env, .xlsx, .csv) en ~0,3 segundos, ignorando .git e node_modules para evitar conflitos.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Slug e projects-map.json (🔵 Intermedio)
- **Nunha frase**: Un slug é un nome simplificado sen acentos nin espazos para enderezos web; o mapa JSON traduce cada slug cara ao nome real do teu cartafol.
- **Nesta arquitectura**: Como GitHub non admite acentos nin espazos nos nomes de repositorio, projects-map.json permite conservar cartafoles lexibles de forma idéntica en todos os equipos.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Efecto búmerang (🔵 Intermedio)
- **Nunha frase**: Cando borras un cartafol localmente pero a sincronización automática volve descargalo do servidor porque segue constando como activo.
- **Nesta arquitectura**: Nesta arquitectura ocorre se eliminas un proxecto do disco sen quitalo antes de projects-map.json: o script detéctao como ausente e volve clonalo desde GitHub.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

## Nodo 24/7, Contedores e Rede

### Nodo 24/7 e NAS doméstico (🟢 Básico)
- **Nunha frase**: Un pequeno ordenador ou servidor de almacenamento doméstico (NAS) aceso todo o día que fai copias automáticas sen que teñas que intervir.
- **Nesta arquitectura**: É unha peza opcional (Nivel 4). Executa sync-nas.sh cada 15 minutos para manter unha copia local permanente de todos os repositorios e da canle rclone, e pode ser un NAS Synology/QNAP, un Mini-PC ou unha Raspberry Pi.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Mini-PC e Raspberry Pi (🔵 Intermedio)
- **Nunha frase**: Ordenadores moi compactos e de baixo consumo eléctrico que poden facer de servidor doméstico 24/7 por moito menos custo ca un NAS tradicional.
- **Nesta arquitectura**: Calquera Mini-PC Intel N100 ou unha Raspberry Pi 4/5 con SSD USB/NVMe executa Linux, Git, rclone e Python 3 cun consumo de só 3 a 12 W, suficiente para gobernar +50 proxectos cada 15 minutos.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Versionado semántico (SemVer e VERSION.json) (🔵 Intermedio)
- **Nunha frase**: Sistema de numeración de versións en tres cifras (MAJOR.MINOR.PATCH, como 1.2.0) que indica de contado se un cambio corrixe, engade funcións ou rompe compatibilidade.
- **Nesta arquitectura**: Esta guía publica a versión actual en VERSION.json para que o teu axente compare a túa instalación local coa última versión publicada e propoña actualizacións seguras sen sobrescribir as túas notas.
- **Piar relacionado:** [Novidades](novetats.md)

### Client ID OAuth propio (🟠 Avanzado)
- **Nunha frase**: Unha credencial gratuíta creada na túa conta de Google Cloud para que rclone conecte directamente co teu Google Drive sen depender dunha clave compartida.
- **Nesta arquitectura**: O client_id xenérico compartido de rclone para Google Drive retírase en 2026. Crear unha app OAuth propia (en modo Produción) ou usar Nextcloud/WebDAV/S3 garante estabilidade e control total de acceso.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### RAID (redundancia de discos) (🟠 Avanzado)
- **Nunha frase**: Sistema que combina dous ou máis discos duros nun servidor para que, se un disco falla fisicamente, os datos sigan intactos no outro.
- **Nesta arquitectura**: O RAID protexe contra avarías de hardware no nodo 24/7, pero non substitúe as copias externas (offsite) nin os snapshots porque un borrado accidental replícase ao instante en todos os discos do RAID.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Snapshots inmutables (Btrfs / ZFS) (🟠 Avanzado)
- **Nunha frase**: Instantáneas de só lectura do disco que che permiten viaxar atrás no tempo e recuperar ficheiros de horas ou días anteriores en segundos.
- **Nesta arquitectura**: Os sistemas de ficheiros Btrfs e ZFS crean snapshots sen duplicar todo o espazo en disco. Son a defensa definitiva fronte a borrados accidentais ou ataques de ransomware no nodo doméstico 24/7.
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### Docker e contedor (🟠 Avanzado)
- **Nunha frase**: Unha «caixa illada» de software que empaqueta un servizo con todo o necesario para funcionar igual en calquera servidor Linux.
- **Nesta arquitectura**: No Nivel 4 úsase para executar de forma limpa e repetible os procesos automáticos do nodo 24/7 (e, na folla de ruta, un visor web nginx de só lectura do Coordinador).
- **Piar relacionado:** [Backup 3-2-1 e RGPD](sincronitzacio.md)

### VPN privada (Tailscale) (🟠 Avanzado)
- **Nunha frase**: Un túnel cifrado privado que conecta o teu móbil e os teus ordenadores co servidor da casa coma se estivesen na mesma rede local, sen abrir portos a Internet.
- **Nesta arquitectura**: Permite consultar o panel WORKSPACE_DASHBOARD.html desde o móbil de forma segura cando estás fóra da casa sen expoñer nunca ningún dato do workspace á rede pública.
- **Piar relacionado:** [Evolución e madurez](maduresa.md)

