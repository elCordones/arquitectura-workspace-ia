# Memòria Acotada en 3 Capes i Notes Compartides

> Tenir 50 projectes no satura la memòria d'un agent perquè no es llegeixen tots alhora. El perill real és un únic PROJECT_STATUS.md que creix sense fre sessió rere sessió.

## Anatomia de les 3 capes actives + arxiu fred

| Capa | Fitxers | Sostre | Quan es llegeix | Funció principal |
| --- | --- | --- | --- | --- |
| Capa 1 · Regles fixes | GEMINI.md / CLAUDE.md / AGENTS.md | ~350 paraules | Sempre (arrencada) | Protocol de continuïtat, normes RGPD i regla del sostre. |
| Capa 2 · Experiència compartida | PROFILE.md + notes/INDEX.md | <= 400 paraules | Sempre / transversal | Entorn operatiu, eines preferides i decisions vàlides per a tots els projectes. |
| Capa 3 · Estat viu de projecte | PROJECT_STATUS.md | <= 2.000 paraules | Només en entrar al projecte | Especificacions vigents, última sessió, Checkpoint exacte i tasques [ ]. |
| Arxiu fred (sense pèrdua) | HISTORIC_SESSIONS.md | Sense límit | Només sota demanda | Actes històriques i llistes [x] antigues. 0 tokens a l'inici de sessió. |

## Notes compartides entre projectes sense duplicacions

Una correcció feta treballant en un projecte (per exemple: «no proposis botons de VS Code perquè treballo en CLI», o «cal migrar a OAuth propi per a rclone») ha de servir per a tots els altres projectes. Això viu dins del repositori central de configuració (workspace-config/) en dos fitxers ultracurts: PROFILE.md (~160 paraules) i notes/INDEX.md (~170 paraules).

Quan un apunt transversal creix més enllà de 5–8 línies, s'extreu a un fitxer específic dins notes/&lt;tema&gt;.md i a INDEX.md només hi queda una línia d'enllaç. Així el conjunt transversal es manté sempre al voltant de les 300–400 paraules.

> **El cas real de les 16.000 paraules (per què cal un sostre)**: En auditar el nostre propi workspace abans d'implantar el sostre, la mitjana dels 50 projectes era saludable (1.042 paraules), però un projecte molt actiu amb 33 sessions acumulades havia arribat a 16.000 paraules (871 línies) i fins i tot contenia tasques duplicades literalment. En aplicar la rotació lossless cap a HISTORIC_SESSIONS.md, el fitxer viu va baixar a 1.705 paraules conservant el 100% de l'històric consultable.

## Rotació determinista vs «Agent del son» (dreaming nocturn)

El model de Memòria expandida proposa un repàs diari amb IA que rellegeix converses, consolida les capes i mesura cada document amb objectius i límits de paraules. És una idea excel·lent quan es combinen moltes converses informals.

En la nostra arquitectura separem detecció i redacció: la vigilància i l'auditoria són deterministes a cost zero de tokens —scan_projects.py avisa automàticament a la pestanya Auditoria si cap projecte supera les 2.000 paraules o acumula commits posteriors a la darrera sessió documentada—, mentre que la compactació lossless en si també l'executa l'agent al tancament de sessió o amb el botó de prompt CLI, sempre sota supervisió humana directa.

## Cerca local sota demanda en transcripcions (transcript.jsonl)

Per evitar carregar converses antigues a la finestra de context, el kit inclou l'script opcional kit/search_transcripts.py (Python 3 pur, 0 dependències). Permet localitzar decisions concretes, ordres o fragments dins els fitxers transcript.jsonl i transcript_full.jsonl locals filtrant per paraula clau, expressió regular o rol.

Així, quan necessites recuperar un detall d'una sessió passada que no va quedar a HISTORIC_SESSIONS.md, l'agent només llegeix el fragment exacte amb línia i identificador de conversa.

### Exemple d'ús de search_transcripts.py

```bash
python kit/search_transcripts.py "rclone crypt" --limit 10
python kit/search_transcripts.py "oauth|tailscale" --regex --role user --full
```
