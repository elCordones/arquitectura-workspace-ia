# Memoria Acoutada en 3 Capas e Notas Compartidas

> Ter 50 proxectos non satura a memoria dun axente porque non se len todos á vez. O perigo real é un único PROJECT_STATUS.md que medra sen freo sesión tras sesión.

## Anatomía das 3 capas activas + arquivo frío

| Capa | Ficheiros | Teito | Cando se le | Función principal |
| --- | --- | --- | --- | --- |
| Capa 1 · Regras fixas | GEMINI.md / CLAUDE.md / AGENTS.md | ~350 palabras | Sempre (arrinque) | Protocolo de continuidade, normas RGPD e regra do teito. |
| Capa 2 · Experiencia compartida | PROFILE.md + notes/INDEX.md | <= 400 palabras | Sempre / transversal | Contorna operativa, ferramentas preferidas e decisións válidas para todos os proxectos. |
| Capa 3 · Estado vivo de proxecto | PROJECT_STATUS.md | <= 2.000 palabras | Só ao entrar no proxecto | Especificacións vixentes, última sesión, Checkpoint exacto e tarefas [ ]. |
| Arquivo frío (sen perda) | HISTORIC_SESSIONS.md | Sen límite | Só baixo demanda | Actas históricas e listas [x] antigas. 0 tokens ao inicio de sesión. |

## Notas compartidas entre proxectos sen duplicacións

Unha corrección feita traballando nun proxecto (por exemplo: «non propoñas botóns de VS Code porque traballo en CLI», ou «cómpre migrar a OAuth propio para rclone») debe servir para todos os demais proxectos. Iso vive dentro do repositorio central de configuración (workspace-config/) en dous ficheiros ultracurtos: PROFILE.md (~160 palabras) e notes/INDEX.md (~170 palabras).

Cando un apuntamento transversal medra máis alá de 5–8 liñas, extráese a un ficheiro específico dentro de notes/&lt;tema&gt;.md e en INDEX.md só queda unha liña de ligazón. Así o conxunto transversal mantense sempre arredor das 300–400 palabras.

> **O caso real das 16.000 palabras (por que fai falta un teito)**: Ao auditar o noso propio workspace antes de implantar o teito, a media dos 50 proxectos era saudable (1.042 palabras), pero un proxecto moi activo con 33 sesións acumuladas chegara ás 16.000 palabras (871 liñas) e mesmo contiña tarefas duplicadas literalmente. Ao aplicar a rotación lossless cara a HISTORIC_SESSIONS.md, o ficheiro vivo baixou a 1.705 palabras conservando o 100% do histórico consultable.

## Rotación determinista vs «Axente do sono» (dreaming nocturno)

O modelo de Memoria expandida propón un repaso diario con IA que rele conversas, consolida as capas e mide cada documento con obxectivos e límites de palabras. É unha idea excelente cando se combinan moitas conversas informais.

Na nosa arquitectura separamos detección e redacción: a vixilancia e a auditoría son deterministas a custo cero de tokens —scan_projects.py avisa automaticamente na lapela Auditoría se algún proxecto supera as 2.000 palabras ou acumula commits posteriores á última sesión documentada—, mentres que a compactación lossless en si tamén a executa o axente ao peche de sesión ou co botón de prompt CLI, sempre baixo supervisión humana directa.

## Procura local baixo demanda en transcricións (transcript.jsonl)

Para evitar cargar conversas antigas na xanela de contexto, o kit inclúe o script opcional kit/search_transcripts.py (Python 3 puro, 0 dependencias). Permite localizar decisións concretas, comandos ou fragmentos dentro dos ficheiros transcript.jsonl e transcript_full.jsonl locais filtrando por palabra clave, expresión regular ou rol.

Así, cando precisas recuperar un detalle dunha sesión pasada que non quedou en HISTORIC_SESSIONS.md, o axente só le o fragmento exacto coa súa liña e identificador de conversa.

### Exemplo de uso de search_transcripts.py

```bash
python kit/search_transcripts.py "rclone crypt" --limit 10
python kit/search_transcripts.py "oauth|tailscale" --regex --role user --full
```
