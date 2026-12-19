# Instrucciones para trabajar en YouTube Study

Aplicación Python local para estudiar videos mediante subtítulos y análisis extractivo, sin requerir servicios de IA.

## Contexto según la tarea

Elige una entrada, no leas toda la tabla de destinos. Busca el encabezado y lee solo esa sección. Si basta para responder, detente. Para cambiar código, sigue desde ahí a la función afectada y sus pruebas; amplía solo para resolver una dependencia o duda concreta.

| Tarea | Punto de entrada |
|---|---|
| Instalar o usar el CLI | [Instalación](README.md#requisitos-e-instalación) o [uso](README.md#uso) |
| Estudiar o resumir un video | [Skill de resumen](.pi/skills/video-study-summary/SKILL.md) |
| Corregir o modificar código | [Mapa por tarea](docs/architecture.md#responsabilidades) |
| Evaluar heurísticas o añadir fixtures | [Métricas](docs/quality.md#métricas) o [añadir un caso](docs/quality.md#añadir-un-caso) |
| Retomar trabajo pendiente | [Fase activa](PLAN.md#trabajo-pendiente); las prioridades solo se mantienen allí |

## Reglas esenciales

- Mantener compatible `python app.py "URL"` y el flujo local sin Ollama.
- Usar un venv y las dependencias del proyecto, no el `yt-dlp` de apt.
- No versionar materiales generados en `data/videos/`.
- No leer transcripciones largas completas ni VTT o materiales de `data/videos/` completos salvo petición explícita. Usar búsquedas y fragmentos limitados.
- Las lecturas de `library.json` no lo reparan ni reescriben; la recuperación es explícita mediante `rebuild-library`.
- Una publicación interrumpida se completa repitiendo `study`, `analyze` o `export`. No añadir journals o rollback sin un requisito nuevo.
- Conservar respuesta extractiva, timestamp y extracto fuente en preguntas y flashcards; nunca introducir respuestas placeholder.
- Sin `webpage_url`, los exportadores deben mostrar un timestamp legible.
- Incrementar `ANALYSIS_FORMAT_VERSION` ante cambios incompatibles en artefactos y permitir regeneración local mediante `analyze`.
- Preferir módulos pequeños en `src/youtube_study/`.
- Usar fixtures pequeños: las pruebas no deben descargar videos, leer datos reales de `data/`, usar servicios de IA, API keys o red.
- Ejecutar planes por fases cortas, con un máximo de cinco pasos antes de pausar.

## Validación

Después de cambiar Python, ejecutar `./scripts/check.sh` completo aunque solo se hayan consultado pruebas específicas. No reducir el umbral global de cobertura.

Para cambios exclusivamente documentales, comprobar enlaces, rutas, comandos descritos y `git diff --check`; no es necesario repetir pruebas de Python sin cambios funcionales.
