# 3 Geruzako Memoria Mugatua eta Ohar Partekatuak

> 50 proiektu izateak ez du agente baten memoria asetzen, ez baitira denak batera irakurtzen. Benetako arriskua saioz saio mugarik gabe hazten den PROJECT_STATUS.md bakar bat da.

## 3 geruza aktiboen + artxibo hotzaren anatomia

| Geruza | Fitxategiak | Muga | Noiz irakurtzen den | Funtzio nagusia |
| --- | --- | --- | --- | --- |
| 1. geruza · Arau finkoak | GEMINI.md / CLAUDE.md / AGENTS.md | ~350 hitz | Beti (abiaraztean) | Jarraipen-protokoloa, DBEO arauak eta hitz-mugaren araua. |
| 2. geruza · Esperientzia partekatua | PROFILE.md + notes/INDEX.md | <= 400 hitz | Beti / zeharkakoa | Ingurune operatiboa, gogoko tresnak eta proiektu guztietarako baliozko erabakiak. |
| 3. geruza · Proiektuaren egoera bizia | PROJECT_STATUS.md | <= 2.000 hitz | Proiektuan sartzean soilik | Indarrean dauden zehaztapenak, azken saioa, kontrol-puntu zehatza eta [ ] atazak. |
| Artxibo hotza (galerarik gabe) | HISTORIC_SESSIONS.md | Mugarik gabe | Eskaeraren arabera soilik | Akta historikoak eta [x] zerrenda zaharrak. 0 token saioaren hasieran. |

## Proiektuen artean partekatutako oharrak, bikoizketarik gabe

Proiektu batean lanean egindako zuzenketa batek (adibidez: «ez proposatu VS Codeko botoirik, CLIn lan egiten baitut», edo «rclone-rako OAuth propiora migratu behar da») gainerako proiektu guztietarako balio behar du. Hori konfigurazio-biltegi zentralean (workspace-config/) bizi da, bi fitxategi oso laburretan: PROFILE.md (~160 hitz) eta notes/INDEX.md (~170 hitz).

Zeharkako ohar bat 5–8 lerrotik gora hazten denean, notes/&lt;gaia&gt;.md barruko fitxategi espezifiko batera ateratzen da, eta INDEX.md fitxategian esteka-lerro bakar bat geratzen da. Horrela, zeharkako multzoa beti 300–400 hitz inguruan mantentzen da.

> **16.000 hitzeko kasu erreala (zergatik behar den muga bat)**: Muga ezarri aurretik gure lan-eremua auditatzean, 50 proiektuen batez bestekoa osasuntsua zen (1.042 hitz), baina pilatutako 33 saio zituen proiektu oso aktibo bat 16.000 hitzetara (871 lerro) iritsi zen, eta hitzez hitz bikoiztutako atazak ere bazituen. HISTORIC_SESSIONS.md fitxategira galera gabeko errotazioa aplikatzean, fitxategi bizia 1.705 hitzera jaitsi zen, kontsultatzeko moduko historikoaren % 100 gordez.

## Errotazio determinista vs «Loaren agentea» (gaueko dreaming-a)

Memoria hedatua ereduak eguneroko berrikuspen bat proposatzen du AArekin, elkarrizketak berrirakurri, geruzak finkatu eta dokumentu bakoitza hitz-helburu eta mugekin neurtzeko. Ideia bikaina da elkarrizketa informal ugari uztartzen direnean.

Gure arkitekturan detekzioa eta idazketa bereizten ditugu: zaintza eta auditoria deterministak dira zero tokeneko kostuan —scan_projects.py scriptak automatikoki abisatzen du Auditoria fitxan proiekturen batek 2.000 hitz gainditzen baditu edo dokumentatutako azken saioa baino berriagoak diren commitak baditu—, eta galera gabeko trinkotzea bera agenteak exekutatzen du saioaren itxieran edo CLI promptaren botoiarekin, beti giza ikuskaritza zuzenaren pean.

## Eskaripeko bilaketa lokala transkripzioetan (transcript.jsonl)

Testuinguru-leihoan elkarrizketa zaharrak kargatzea saihesteko, kitak aukerako kit/search_transcripts.py scripta dakar (Python 3 hutsa, 0 mendekotasun). Tokiko transcript.jsonl eta transcript_full.jsonl fitxategietan erabaki zehatzak, komandoak edo zatiak bilatzeko aukera ematen du, gako-hitz, adierazpen erregular edo rolaren arabera iragaziz.

Horrela, HISTORIC_SESSIONS.md fitxategian geratu ez zen aurreko saio bateko xehetasun bat berreskuratu behar duzunean, agenteak dagokion lerro eta elkarrizketa-identifikatzailearekin zati zehatza baino ez du irakurtzen.

### search_transcripts.py erabiltzeko adibidea

```bash
python kit/search_transcripts.py "rclone crypt" --limit 10
python kit/search_transcripts.py "oauth|tailscale" --regex --role user --full
```
