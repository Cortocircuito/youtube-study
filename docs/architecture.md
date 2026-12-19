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

Todos los módulos siguientes están en `src/youtube_study/`.

| Módulo | Responsabilidad |
|---|---|
| `cli.py`, `errors.py` | Argumentos, presentación y errores esperables sin traceback |
| `service.py` | Orquestación de descarga, análisis, exportación e indexación |
| `downloader.py` | Adaptación a yt-dlp, inventario y selección de subtítulos |
| `metadata.py`, `models.py` | Validación de metadata y contratos de persistencia |
| `transcript.py`, `text_units.py` | Limpieza y reconstrucción de texto con evidencia |
| `analyzer.py`, `concepts.py` | Ideas, conceptos, preguntas y tarjetas heurísticas |
| `study_models.py` | Resultado estructurado, evidencia y versión de análisis |
| `tool_catalog.py`, `tool_catalog.json` | Catálogo versionado de herramientas y aliases |
| `exporter.py` | Markdown, JSON, transcripciones y Anki |
| `artifacts.py` | Staging y reemplazo atómico por archivo |
| `library.py`, `search.py` | Índice JSON y búsqueda textual local |
| `quality.py` | Evaluación sobre corpus sanitizado |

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
