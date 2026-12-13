# Memoria Acotada en 3 Capas y Notas Compartidas

> Tener 50 proyectos no satura la memoria de un agente porque no se leen todos a la vez. El peligro real es un único PROJECT_STATUS.md que crece sin freno sesión tras sesión.

## Anatomía de las 3 capas activas + archivo frío

| Capa | Archivos | Techo | Cuándo se lee | Función principal |
| --- | --- | --- | --- | --- |
| Capa 1 · Reglas fijas | GEMINI.md / CLAUDE.md / AGENTS.md | ~350 palabras | Siempre (arranque) | Protocolo de continuidad, normas RGPD y regla del techo. |
| Capa 2 · Experiencia compartida | PROFILE.md + notes/INDEX.md | <= 400 palabras | Siempre / transversal | Entorno operativo, herramientas preferidas y decisiones válidas para todos los proyectos. |
| Capa 3 · Estado vivo de proyecto | PROJECT_STATUS.md | <= 2.000 palabras | Solo al entrar al proyecto | Especificaciones vigentes, última sesión, Checkpoint exacto y tareas [ ]. |
| Archivo frío (sin pérdida) | HISTORIC_SESSIONS.md | Sin límite | Solo bajo demanda | Actas históricas y listas [x] antiguas. 0 tokens al inicio de sesión. |

## Notas compartidas entre proyectos sin duplicaciones

Una corrección hecha trabajando en un proyecto (por ejemplo: «no propongas botones de VS Code porque trabajo en CLI», o «hay que migrar a OAuth propio para rclone») debe servir para todos los demás proyectos. Esto vive dentro del repositorio central de configuración (workspace-config/) en dos archivos ultracortos: PROFILE.md (~160 palabras) y notes/INDEX.md (~170 palabras).

Cuando un apunte transversal crece más allá de 5–8 líneas, se extrae a un archivo específico dentro de notes/&lt;tema&gt;.md y en INDEX.md solo queda una línea de enlace. Así el conjunto transversal se mantiene siempre en torno a las 300–400 palabras.

> **El caso real de las 16.000 palabras (por qué hace falta un techo)**: Al auditar nuestro propio workspace antes de implantar el techo, la media de los 50 proyectos era saludable (1.042 palabras), pero un proyecto muy activo con 33 sesiones acumuladas había alcanzado las 16.000 palabras (871 líneas) e incluso contenía tareas duplicadas literalmente. Al aplicar la rotación lossless hacia HISTORIC_SESSIONS.md, el archivo vivo bajó a 1.705 palabras conservando el 100% del histórico consultable.

## Rotación determinista frente al «Agente del sueño» (dreaming nocturno)

El modelo de Memoria expandida propone un repaso diario con IA que relee conversaciones, consolida las capas y mide cada documento con objetivos y límites de palabras. Es una idea excelente cuando se combinan muchas conversaciones informales.

En nuestra arquitectura separamos detección y redacción: la vigilancia y la auditoría son deterministas a coste cero de tokens —scan_projects.py avisa automáticamente en la pestaña Auditoría si algún proyecto supera las 2.000 palabras o acumula commits posteriores a la última sesión documentada—, mientras que la compactación lossless en sí también la ejecuta el agente al cierre de sesión o mediante el botón de prompt CLI, siempre bajo supervisión humana directa.

## Búsqueda local bajo demanda en transcripciones (transcript.jsonl)

Para evitar cargar conversaciones antiguas en la ventana de contexto, el kit incluye el script opcional kit/search_transcripts.py (Python 3 puro, 0 dependencias). Permite localizar decisiones concretas, comandos o fragmentos dentro de los archivos transcript.jsonl y transcript_full.jsonl locales filtrando por palabra clave, expresión regular o rol.

Así, cuando necesitas recuperar un detalle de una sesión pasada que no quedó en HISTORIC_SESSIONS.md, el agente solo lee el fragmento exacto con su línea e identificador de conversación.

### Ejemplo de uso de search_transcripts.py

```bash
python kit/search_transcripts.py "rclone crypt" --limit 10
python kit/search_transcripts.py "oauth|tailscale" --regex --role user --full
```
