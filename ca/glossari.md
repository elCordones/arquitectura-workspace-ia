# Glossari d'Arquitectura de Workspace IA

> Cada concepte del corpus s'explica en dues capes: una definició planera d'una sola frase (sense argot) i el seu paper concret dins l'arquitectura. Pots cercar o filtrar per nivell de lectura i bloc temàtic.

## IA, Prompts i Context

### Agent d'escriptori / CLI (🟢 Bàsic)
- **En 1 frase**: Un assistent d'IA que treballa directament dins les carpetes del teu ordinador (des del terminal o un editor), no només dins d'un xat web.
- **En aquesta arquitectura**: Eines com AGY CLI, Claude Code, Codex o Gemini CLI poden llegir fitxers locals, editar codi i executar scripts. Aquesta arquitectura ordena les carpetes perquè qualsevol d'aquests agents recuperi el context en segons.
- **Pilar relacionat:** [Visió general](index.md)

### Finestra de context i tokens (🟢 Bàsic)
- **En 1 frase**: La «memòria de treball» limitada que té un model d'IA en cada conversa, mesurada en fragments de text anomenats tokens.
- **En aquesta arquitectura**: Si carregues fitxers d'estat massa llargs, la finestra s'omple de soroll, augmenta el cost i l'agent perd precisió (degradació del context). Per això les 3 capes actives tenen sostres estrictes de paraules.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Prompt (indicació estructurada) (🟢 Bàsic)
- **En 1 frase**: L'encàrrec escrit que dones a l'agent d'IA per explicar-li què ha de fer, amb quins límits i quin resultat esperes.
- **En aquesta arquitectura**: A la guia trobaràs prompts copiables en 1 clic per auditar el teu equip en mode lectura, compactar fitxers inflats o comprovar versions. A més, el Coordinador genera automàticament un prompt CLI amb el Checkpoint de cada projecte.
- **Pilar relacionat:** [Autodiagnosi i Prompts](diagnostic.md)

### Markdown (.md) (🟢 Bàsic)
- **En 1 frase**: Un format de text pla molt lleuger que fa servir símbols senzills (# títols, - llistes, [ ] tasques) i es pot llegir tant en qualsevol editor com per una IA.
- **En aquesta arquitectura**: Tota la memòria viva de l'arquitectura (GEMINI.md, PROFILE.md, PROJECT_STATUS.md i HISTORIC_SESSIONS.md) es desa en Markdown perquè no depèn de cap programa propietari i els agents l'entenen sense fricció.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Marc MIAE 2.1 (🟢 Bàsic)
- **En 1 frase**: Estàndard educatiu creat per Juan José de Haro per declarar amb transparència quin grau de participació ha tingut la IA en una obra o tasca.
- **En aquesta arquitectura**: En lloc d'una etiqueta genèrica, aquesta guia declara el nivell MIAE 2.1 per components: Nivell 4 (Cocreació) per a arquitectura, codi i versió en català, i Nivell 5 (Supervisió humana) per a les traduccions automàtiques.
- **Pilar relacionat:** [Crèdits i transparència](credits.md)

### Agnòstic d'eina (🔵 Intermedi)
- **En 1 frase**: Dissenyat per funcionar igual de bé amb qualsevol programa o proveïdor, sense quedar lligat a una única plataforma.
- **En aquesta arquitectura**: Com que l'arquitectura es basa en fitxers de text (.md, .json), Git i Python 3 estàndard, pots saltar d'AGY CLI a Claude Code, Codex o Gemini CLI sense perdre ni una sola nota ni reconfigurar el workspace.
- **Pilar relacionat:** [Visió general](index.md)

### LLMS.md (índex per a agents) (🔵 Intermedi)
- **En 1 frase**: Un fitxer resum en text pla col·locat a l'arrel d'una web perquè un agent d'IA en comprengui l'estructura d'un sol cop d'ull.
- **En aquesta arquitectura**: Quan enganxes un prompt d'auditoria o implantació, l'agent llegeix primer LLMS.md i accedeix directament a les versions .md de cada pàgina sense malgastar tokens analitzant codi HTML visual.
- **Pilar relacionat:** [Visió general](index.md)

### MCP (Model Context Protocol) (🟠 Avançat)
- **En 1 frase**: Protocol obert que permet connectar un agent d'IA amb eines externes, bases de dades o serveis locals de manera segura.
- **En aquesta arquitectura**: Els fitxers de configuració MCP (com mcp_config.json) sovint contenen tokens o rutes privades; per això l'arquitectura els bloqueja a Git mitjançant .gitignore_global i els sincronitza exclusivament pel canal privat de rclone.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

## Memòria Acotada i Coordinador

### Workspace (espai de treball) (🟢 Bàsic)
- **En 1 frase**: La carpeta principal del teu ordinador on conviuen ordenadament tots els teus projectes, notes i scripts.
- **En aquesta arquitectura**: En aquesta arquitectura el workspace actua com un ecosistema unificat: conté la carpeta central de configuració (workspace-config/), els projectes amb prefixos i els índexs generats pel Coordinador.
- **Pilar relacionat:** [Coordinador](coordinador.md)

### Memòria acotada (sostre de paraules) (🟢 Bàsic)
- **En 1 frase**: Posar un límit màxim de mida als fitxers que llegeix l'agent en obrir una sessió perquè continuï sent ràpid i precís.
- **En aquesta arquitectura**: S'estructura en 3 capes actives: regles fixes (~350 paraules), perfil i notes compartides (<= 400 paraules) i estat viu del projecte PROJECT_STATUS.md (<= 2.000 paraules), auditat automàticament per scan_projects.py.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Checkpoint (punt de control) (🟢 Bàsic)
- **En 1 frase**: Un paràgraf breu al final de cada sessió que resumeix exactament on has deixat la feina i quin és el pas següent.
- **En aquesta arquitectura**: El Coordinador extreu automàticament el Checkpoint de cada PROJECT_STATUS.md per mostrar-lo al tauler HTML i injectar-lo al prompt CLI, eliminant la necessitat de reexplicar el context a l'agent.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Arxiu fred (HISTORIC_SESSIONS.md) (🔵 Intermedi)
- **En 1 frase**: Un fitxer històric on es desen les actes antigues perquè no es perdi res, però que l'agent només consulta si li ho demanes expressament.
- **En aquesta arquitectura**: Separar l'estat viu (PROJECT_STATUS.md) de l'arxiu fred (HISTORIC_SESSIONS.md) garanteix 0 tokens consumits per l'històric a l'inici de sessió mentre es conserva la traçabilitat completa del projecte.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Rotació lossless (sense pèrdua) (🔵 Intermedi)
- **En 1 frase**: Moure informació antiga d'un fitxer actiu cap a l'arxiu històric sense esborrar ni resumir dades importants.
- **En aquesta arquitectura**: Quan un PROJECT_STATUS.md supera les 2.000 paraules, la rotació lossless trasllada les actes anteriors i les tasques [x] completades a HISTORIC_SESSIONS.md. En el cas real documentat, va reduir un fitxer de 16.000 a 1.705 paraules (-89%).
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Manteniment determinista (🔵 Intermedi)
- **En 1 frase**: Un procés basat en regles fixes i codi previsible que sempre dóna el mateix resultat, sense dependre de la improvisació d'una IA ni gastar tokens.
- **En aquesta arquitectura**: A diferència d'un «agent del son» nocturn que rellegeix converses amb IA, scan_projects.py audita determinísticament paraules, estat Git i tasques pendents en ~10 segons a cost zero i sota supervisió humana.
- **Pilar relacionat:** [Memòria acotada](memoria.md)

### Taxonomia plana per prefixos (🔵 Intermedi)
- **En 1 frase**: Posar totes les carpetes de projecte en un sol nivell identificant-ne l'àmbit amb un prefix al nom (com EDU -, JOC -, NAS - o PERS -).
- **En aquesta arquitectura**: Evita arbres de subcarpetes profunds que trenquen rutes a Windows o compliquen els scripts, manté l'ordre alfabètic natural i permet que el Coordinador classifiqui automàticament cada projecte per àmbit.
- **Pilar relacionat:** [Coordinador](coordinador.md)

### JSON (WORKSPACE_INDEX.json) (🔵 Intermedi)
- **En 1 frase**: Format estàndard de dades estructurades en parells clau-valor que qualsevol script o eina informàtica pot llegir fàcilment.
- **En aquesta arquitectura**: El Coordinador genera WORKSPACE_INDEX.json amb les mètriques de tots els projectes, i també llegeix fitxers JSON lleugers com extra-projects.json (carpetes locals fora de Git) o projects-map.json.
- **Pilar relacionat:** [Coordinador](coordinador.md)

## Git, Doble Canal i Privacitat RGPD

### Git i repositori (🟢 Bàsic)
- **En 1 frase**: Sistema de control de versions que desa tot l'historial de canvis del codi i dels fitxers de text per sincronitzar-los i poder tornar enrere.
- **En aquesta arquitectura**: A l'arquitectura forma el Canal A (només codi, perfil, notes i skills cap a GitHub Privat). Mai s'hi pugen dades d'alumnat ni secrets, i mai s'ha de posar un client genèric de núvol (Dropbox/OneDrive) sobre carpetes .git.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Commit (🟢 Bàsic)
- **En 1 frase**: Una «foto» desada dins de Git que registra un conjunt de canvis concrets juntament amb la data i una nota explicativa.
- **En aquesta arquitectura**: El Coordinador analitza els commits dels darrers 14 dies de cada projecte per alimentar la pestanya d'Activitat i mostrar el semàfor Git (canvis locals sense desar o pendents de pujar).
- **Pilar relacionat:** [Coordinador](coordinador.md)

### Fitxer .env i claus API (🟢 Bàsic)
- **En 1 frase**: Arxius de text ocults on es guarden contrasenyes, tokens i claus d'accés privades perquè no quedin escrites dins del codi font.
- **En aquesta arquitectura**: Si un fitxer .env es puja per error a GitHub, les claus queden compromeses a l'historial. L'arquitectura els exclou globalment a Git i els replica únicament pel canal privat de rclone.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### RGPD i tallafocs de dades (🟢 Bàsic)
- **En 1 frase**: El Reglament General de Protecció de Dades europeu i les barreres tècniques que garanteixen que cap dada personal o d'alumnat surti d'entorns autoritzats.
- **En aquesta arquitectura**: El tallafocs RGPD separa físicament el codi (Git) de fulls de càlcul d'alumnat (.xlsx, .csv, .db) i secrets (.env), bloquejant-los a l'origen amb .gitignore_global. A més, aquest web no usa cookies ni peticions a tercers.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### .gitignore_global (core.excludesfile) (🔵 Intermedi)
- **En 1 frase**: Una llista global de normes que prohibeix automàticament a Git rastrejar o pujar fitxers sensibles en qualsevol projecte de l'ordinador.
- **En aquesta arquitectura**: En configurar core.excludesfile una sola vegada al sistema, cap oblit en un repositori nou no pot provocar la pujada accidental de fitxers .env, .xlsx, .csv, .db o mcp_config.json a GitHub.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Regla de backup 3-2-1 (🔵 Intermedi)
- **En 1 frase**: Bona pràctica universal de còpies de seguretat: tenir 3 còpies de les dades, en 2 suports diferents, amb almenys 1 còpia fora de casa.
- **En aquesta arquitectura**: Aquí es compleix combinant els discos dels ordinadors (sobretaula i portàtil), un node domèstic 24/7 amb RAID/snapshots i còpies externes versionades fora del domicili (GitHub Privat + núvol privat via rclone).
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### rclone (🔵 Intermedi)
- **En 1 frase**: Eina lliure i lleugera de línia d'ordres que copia selectivament fitxers cap al teu núvol privat (Google Drive, Nextcloud, WebDAV o S3).
- **En aquesta arquitectura**: Constitueix el Canal B de l'arquitectura: mitjançant rclone-filter.txt només sincronitza els arxius privats o sensibles (.env, .xlsx, .csv) en ~0,3 segons, ignorant .git i node_modules per evitar conflictes.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Slug i projects-map.json (🔵 Intermedi)
- **En 1 frase**: Un slug és un nom simplificat sense accents ni espais per a adreces web; el mapa JSON tradueix cada slug cap al nom real de la carpeta.
- **En aquesta arquitectura**: Com que GitHub no admet accents ni espais als noms de repositori, projects-map.json permet conservar carpetes llegibles com «EDU - Organització classe 5è» de forma idèntica a tots els equips.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Efecte bumerang (🔵 Intermedi)
- **En 1 frase**: Quan esborres una carpeta localment però la sincronització automàtica te la torna a baixar del servidor perquè encara consta com a activa.
- **En aquesta arquitectura**: En aquesta arquitectura passa si suprimeixes un projecte del disc sense treure'l abans de projects-map.json: el script el detecta com a absent i el torna a clonar des de GitHub.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

## Node 24/7, Contenidors i Xarxa

### Node 24/7 i NAS domèstic (🟢 Bàsic)
- **En 1 frase**: Un petit ordinador o servidor d'emmagatzematge domèstic (NAS) encès tot el dia que fa còpies automàtiques sense que hagis d'intervenir-hi.
- **En aquesta arquitectura**: És una peça opcional (Nivell 4). Executa sync-nas.sh cada 15 minuts per mantenir una còpia local permanent de tots els repositoris i del canal rclone, i pot ser un NAS Synology/QNAP, un Mini-PC o una Raspberry Pi.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Mini-PC i Raspberry Pi (🔵 Intermedi)
- **En 1 frase**: Ordinadors molt compactes i de baix consum elèctric que poden fer de servidor domèstic 24/7 per molt menys cost que un NAS tradicional.
- **En aquesta arquitectura**: Qualsevol Mini-PC Intel N100 o una Raspberry Pi 4/5 amb SSD USB/NVMe executa Linux, Git, rclone i Python 3 amb un consum de només 3 a 12 W, suficient per governar +50 projectes cada 15 minuts.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Versionat semàntic (SemVer i VERSION.json) (🔵 Intermedi)
- **En 1 frase**: Sistema de numeració de versions en tres xifres (MAJOR.MINOR.PATCH, com 1.2.0) que indica de seguida si un canvi és menor, afegeix funcions o trenca compatibilitat.
- **En aquesta arquitectura**: Aquesta guia publica la versió actual a VERSION.json perquè el teu agent pugui comparar la teva instal·lació local amb l'última versió publicada i proposar actualitzacions segures sense sobreescriure les teves notes.
- **Pilar relacionat:** [Novetats](novetats.md)

### Client ID OAuth propi (🟠 Avançat)
- **En 1 frase**: Una credencial gratuïta creada al teu compte de Google Cloud perquè rclone connecti directament amb el teu Google Drive sense dependre d'una clau compartida.
- **En aquesta arquitectura**: El client_id genèric compartit de rclone per a Google Drive es retira el 2026. Crear una app OAuth pròpia (en mode Producció) o fer servir Nextcloud/WebDAV/S3 garanteix estabilitat i control total d'accés.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### RAID (redundància de discos) (🟠 Avançat)
- **En 1 frase**: Sistema que combina dos o més discos durs en un servidor perquè, si un disc s'espatlla físicament, les dades continuïn intactes a l'altre.
- **En aquesta arquitectura**: El RAID protegeix contra avaries de maquinari al node 24/7, però no substitueix les còpies externes (offsite) ni els snapshots perquè un esborrat accidental es replica a l'instant a tots els discos del RAID.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Snapshots immutables (Btrfs / ZFS) (🟠 Avançat)
- **En 1 frase**: Instantànies de només lectura del disc que et permeten viatjar enrere en el temps i recuperar fitxers d'hores o dies anteriors en segons.
- **En aquesta arquitectura**: Els sistemes de fitxers Btrfs i ZFS creen snapshots sense duplicar tot l'espai en disc. Són la defensa definitiva davant d'esborrats accidentals o atacs de ransomware al node domèstic 24/7.
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### Docker i contenidor (🟠 Avançat)
- **En 1 frase**: Una «caixa aïllada» de programari que empaqueta un servei amb tot el que necessita per funcionar igual a qualsevol servidor Linux.
- **En aquesta arquitectura**: Al Nivell 4 s'utilitza per executar de manera neta i repetible els processos automàtics del node 24/7 (i, en el full de ruta, un visor web nginx de només lectura del Coordinador).
- **Pilar relacionat:** [Backup 3-2-1 i RGPD](sincronitzacio.md)

### VPN privada (Tailscale) (🟠 Avançat)
- **En 1 frase**: Un túnel xifrat privat que connecta el teu mòbil i els teus ordinadors amb el servidor de casa com si fossin a la mateixa xarxa local, sense obrir ports a Internet.
- **En aquesta arquitectura**: Permet consultar el tauler WORKSPACE_DASHBOARD.html des del mòbil de manera segura quan ets fora de casa sense exposar mai cap dada del workspace a la xarxa pública.
- **Pilar relacionat:** [Evolució i maduresa](maduresa.md)

