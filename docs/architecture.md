# Arquitectura

Aplicación CLI Python con análisis heurístico local. El formato de análisis es v3; la constante `ANALYSIS_FORMAT_VERSION` en `study_models.py` es la referencia del código.

## Flujo principal

```text
app.py → cli.py → service.py
                   ├─ downloader.py → subtítulos VTT
                   ├─ transcript.py → cues limpios
                   ├─ analyzer.py → AnalysisResult
                   ├─ exporter.py → archivos en staging
                   ├─ artifacts.py → publicación por archivo
                   └─ library.py → índice local
```

- `study` descarga subtítulos, analiza y genera artefactos; una URL como primer argumento es su atajo.
- `analyze` regenera los artefactos e índice desde subtítulos locales.
- `export` vuelve a analizar subtítulos locales para producir Markdown o Anki; no concatena Markdown antiguo.
- `list`, `show` y `search` consultan datos locales; `rebuild-library` reconstruye el índice explícitamente.

## Responsabilidades

Empieza por la fila de la tarea. Los módulos están en `src/youtube_study/` y las pruebas en `tests/`. Consulta el [flujo principal](#flujo-principal) si el cambio cruza etapas.

| Tarea | Módulos de entrada | Pruebas de referencia |
|---|---|---|
| Comandos, errores y modo temporal | `cli.py`, `errors.py` | `test_cli.py`, `test_temporary.py` |
| Biblioteca, progreso y borrado | `library.py`, `models.py` · [persistencia](#persistencia-y-recuperación) | `test_library.py`, `test_status.py`, `test_delete.py` |
| Búsqueda en transcripciones | `search.py` | `test_search.py` |
| Generación e indexación | `service.py` | `test_pipeline.py` |
| [Descarga y selección](#descarga-y-selección) | `downloader.py`, `metadata.py` | `test_downloader.py`, `test_metadata.py` |
| Subtítulos y unidades de texto | `transcript.py`, `text_units.py` | `test_transcript.py`, `test_text_units.py` |
| Ideas, conceptos, preguntas y tarjetas | `analyzer.py`, `concepts.py` | `test_analyzer.py` |
| Herramientas y alias | `tool_catalog.py`, `tool_catalog.json` | `test_analyzer.py` |
| [Evidencia](#evidencia-y-límites) y formato de análisis | `study_models.py` | `test_study_models.py` |
| Exportación y publicación | `exporter.py`, `artifacts.py` | `test_exporter.py`, `test_artifacts.py` |
| [Evaluación](quality.md) | `quality.py` | `test_quality.py`, `test_quality_corpus.py` |

## Descarga y selección

La descarga y la selección entre archivos locales son etapas distintas:

- Si se detecta idioma original español o inglés, el servicio solicita una pista de ese idioma, prefiriendo manual y después automática `-orig`. Si no, utiliza los idiomas solicitados.
- La selección usa metadata para distinguir manual, automático original y traducción. Entre archivos disponibles prioriza los idiomas solicitados; admite archivos heredados sin metadata, fallback inglés y finalmente el archivo local más grande.
- yt-dlp ya tiene reintentos acotados y espera exponencial configurados. Esto no implica una transacción de descarga: los VTT se descargan al directorio final y `--force-download` permite sobrescritura.
- El staging descrito abajo protege la generación y exportación, no toda la descarga.

## Persistencia y recuperación

- `data/library.json` indexa videos; los artefactos viven en `data/videos/VIDEO_ID/`. El inventario de archivos está en el [README](../README.md#datos-y-archivos-generados).
- `status` modifica solo el estado manual en `library.json`, sin reordenar entradas. Las entradas antiguas se leen con `status: pending` y `concepts: []` sin migración ni escritura. Son campos opcionales del índice, no cambios de formato del análisis. La reconstrucción conserva el progreso de entradas válidas, pero no puede deducirlo de los artefactos.
- `info.json` conserva metadata, selección de subtítulos y versión del análisis.
- La generación calcula un `AnalysisResult` y renderiza los artefactos en staging antes de publicarlos.
- La publicación es atómica **por archivo**, no para el conjunto. Una interrupción puede dejar generaciones mezcladas; se completa repitiendo el comando.
- La biblioteca se guarda mediante reemplazo atómico. Leerla nunca la repara; `rebuild-library` respalda el índice inválido y reconstruye desde metadata y herramientas locales.
- Los cambios incompatibles de formato requieren subir la versión y permitir regeneración con `analyze`.

## Evidencia y límites

Preguntas y tarjetas conservan respuestas extractivas, timestamps y fragmentos fuente. Las URLs temporales pertenecen a la exportación; sin URL se muestra un timestamp legible.

El sistema no garantiza comprensión semántica de videos largos. La evaluación humana y el corpus automatizado tienen propósitos distintos: véase [calidad](quality.md). Las mejoras no implementadas se mantienen únicamente en [PLAN.md](../PLAN.md).
