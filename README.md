# YouTube Study

Aplicación local para estudiar videos de YouTube a partir de sus subtítulos, sin requerir Ollama ni otros servicios de IA.

## Qué hace

- Descarga subtítulos con `yt-dlp` y elige de forma preferente español manual, español automático original, traducción solicitada, inglés y un fallback controlado.
- Limpia subtítulos VTT, elimina solapamientos cercanos y reconstruye unidades legibles conservando los rangos exactos del texto fuente.
- Excluye del material de estudio ruido inequívoco de producción y penaliza muletillas sin borrar contenido de la transcripción.
- Genera resúmenes extractivos deduplicados, conceptos, preguntas respondidas, flashcards, guía de estudio, un Markdown consolidado y CSV para Anki.
- Conserva la procedencia exacta de las respuestas por fragmento y añade referencias al instante del video en resúmenes, preguntas, tarjetas y Anki.
- Mantiene una biblioteca local y permite listar, consultar, buscar, reanalizar y exportar videos.
- Clasifica hallazgos como herramienta, protocolo, modelo, servicio o candidato heurístico.
- Genera todos los artefactos en staging y los reemplaza de forma atómica por archivo, sin modificar los subtítulos originales.

## Requisitos e instalación

Se requiere **Python 3.11 o superior**. No uses el `yt-dlp` de `apt`: puede estar desactualizado.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Para ejecutar tests, lint y formato de desarrollo:

```bash
pip install -r requirements-dev.txt
./scripts/check.sh
```

## Uso

Estudiar un video nuevo:

```bash
python app.py "https://www.youtube.com/watch?v=Yj51wXMwFwE"
python app.py study "URL" --lang "es-419,es" --out data/videos
```

Para una consulta puntual sin añadir el video a la biblioteca:

```bash
python app.py "URL" --temporary
python app.py study "URL" --temporary --lang es
```

El modo temporal imprime el resumen en Markdown en la terminal. Descarga y procesa el video en una carpeta temporal con su propio índice, incluso si ya tienes el video guardado. Ignora `--out` y reduce la salida de `yt-dlp`. Al finalizar, incluso con un error o Ctrl+C, elimina los materiales temporales. Si quieres conservar solo el resumen, redirige la salida con `> resumen.md`.

Opciones de descarga:

```bash
python app.py study "URL" --quiet
python app.py study "URL" --force-download
```

Las descargas usan reintentos con espera exponencial acotada para errores temporales. Las colecciones
devueltas por yt-dlp se rechazan explícitamente: proporciona la URL de un video individual.

Biblioteca local:

```bash
python app.py list
python app.py show VIDEO_ID
python app.py rebuild-library
```

### Progreso manual

`list` y `show` muestran el estado. Los videos nuevos y los guardados sin estado aparecen como pendientes. Para cambiarlo, elige uno de estos comandos:

```bash
python app.py status VIDEO_ID in_progress  # En estudio
python app.py status VIDEO_ID completed    # Completado
python app.py status VIDEO_ID pending      # Pendiente
```

Si usaste `--out`, indica el mismo directorio. El progreso solo se guarda en `library.json`. Descargar, reanalizar o exportar no marca un video como estudiado. Al reconstruir la biblioteca se conserva el estado si la entrada anterior es válida. Si pierdes el índice o la entrada está dañada, los subtítulos no permiten recuperar el progreso.

### Eliminar un video

Para eliminar un video local, revisa primero el título y la ruta:

```bash
python app.py delete VIDEO_ID         # Vista previa, no modifica nada
python app.py delete VIDEO_ID --yes   # Borrado definitivo
```

`--yes` elimina **toda la carpeta del video**, incluidos archivos añadidos a mano, y su entrada de biblioteca. No afecta al video en YouTube. Si usaste `--out`, indica el mismo directorio en ambos comandos. Si la carpeta ya no existe, el comando confirmado quita la entrada restante. Si falla la actualización del índice tras borrar la carpeta, corrige el error y repite el comando.

Búsqueda, reanálisis y exportación:

```bash
python app.py search "consulta"
python app.py search "consulta" --video VIDEO_ID --limit 5 --context 1
python app.py analyze VIDEO_ID
python app.py export VIDEO_ID --format all
```

`--format` acepta `markdown`, `anki` o `all` (valor predeterminado).

Los errores previstos —video inexistente, metadata local inválida, subtítulos no disponibles o argumentos no válidos— se imprimen sin traceback y el comando termina con código distinto de cero.

Si una publicación se interrumpe, algunos archivos pueden pertenecer a generaciones distintas. Repite `study`, `analyze` o `export`, según corresponda, para completar la generación. Si `data/library.json` está dañado, los comandos de lectura no lo modifican: usa `python app.py rebuild-library`, que respalda el índice inválido antes de reconstruirlo desde `info.json` y `tools.json`.

Si se detecta que el idioma original es español o inglés, se solicita una pista de ese idioma, priorizando subtítulos manuales y después automáticos originales (`-orig`). En otros casos se usan los idiomas solicitados. La selección entre archivos disponibles distingue manuales, originales y traducciones mediante metadata; el fallback inglés no implica descargar automáticamente una pista inglesa adicional.

## Datos y archivos generados

La biblioteca se guarda en `data/library.json`. Cada video se almacena en `data/videos/VIDEO_ID/`:

```txt
VIDEO_ID.<idioma>.vtt
info.json
transcript.txt
transcript.clean.txt
transcript.paragraphs.md
summary.md
tools.md
tools.json
concepts.md
concepts.json
questions.md
flashcards.md
study-guide.md
study.md
anki.csv
```

`tools.json` y `tools.md` incluyen la categoría y procedencia de cada hallazgo. `anki.csv` incorpora tags de video, canal, categoría, procedencia y tipo de pregunta.

El formato de análisis actual es **v3**. Las preguntas y flashcards contienen una respuesta extractiva, un timestamp y un fragmento fuente; sus temas se derivan de relaciones explicativas, recomendaciones concretas, causas o condiciones explícitas. Los conceptos incluyen unigramas y frases compuestas, componentes normalizados de puntuación y referencias temporales. `python app.py analyze VIDEO_ID` regenera análisis antiguos desde los subtítulos locales, sin descargar de nuevo el video.

## Flujo de estudio recomendado

1. Lee `summary.md`.
2. Revisa `tools.md` y `concepts.md`.
3. Intenta responder `questions.md` antes de consultar la respuesta extractiva y su referencia.
4. Repasa `flashcards.md` o importa `anki.csv` en Anki; abre el timestamp para verificar el contexto.
5. Usa `study.md` si prefieres un único documento.

## Desarrollo

La evaluación heurística usa un corpus sanitizado y una línea base versionada. Consulta [la guía de calidad](docs/quality.md) para conocer las métricas, inspeccionar el reporte y añadir casos sin usar datos reales ni red en CI.

Validación completa:

```bash
./scripts/check.sh
```

El script valida el CLI, formato, lint, compilación, tests y una cobertura mínima de 88 %.

## Mapa de documentación

| Documento | Qué consultar |
|---|---|
| [README](README.md) | Instalación, comandos y flujo de estudio actual |
| [Arquitectura](docs/architecture.md) | Módulos, persistencia y recuperación |
| [Calidad](docs/quality.md) | Corpus, métricas y evaluación humana |
| [Reglas para agentes](AGENTS.md) | Restricciones y validación al modificar el repositorio |
| [Trabajo pendiente](PLAN.md) | Prioridades y fases del único plan activo |
| [Skill de resumen](.pi/skills/video-study-summary/SKILL.md) | Instrucciones para que un agente resuma materiales de un video elegido |

### Notas de investigación

Se conservan como material de consulta, no como requisitos, dependencias ni instrucciones de instalación de YouTube Study. Sus herramientas externas y afirmaciones pueden requerir una nueva verificación antes de usarlas:

- [Control de agentes desde el móvil en Xubuntu](research/guia-control-movil-xubuntu.md): configuración personal de acceso remoto, independiente de la aplicación.
- [Harness engineering y plataformas](research/harness-engineering-plataformas-y-futuro.md): síntesis fechada sobre agentes y criterios de diseño; no describe la arquitectura implementada aquí.

## Integración continua

GitHub Actions ejecuta `scripts/check.sh` en cada push y pull request con Python 3.11 y una instalación limpia. No descarga videos ni usa red durante las pruebas.

Ollama, Whisper, GUI, PDF y búsqueda semántica permanecen fuera del alcance actual.
