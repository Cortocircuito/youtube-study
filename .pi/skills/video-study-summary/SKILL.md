---
name: video-study-summary
description: "Trigger: estudiar o resumir un video de YouTube. Si falta ID, URL o ruta explícita, pregunta qué video usar antes de leer materiales."
license: MIT
metadata:
  version: "1.1"
---

## Activation Contract

Usa esta guía para elaborar apuntes en español a partir de materiales de YouTube Study, no para administrar la biblioteca ni modificar el analizador.

## Hard Rules

- No leas materiales antes de identificar el video. No sobrescribas archivos para redactar el resumen sin petición explícita.
- Usa fragmentos limitados. No leas transcripciones, VTT ni materiales completos sin solicitud explícita.
- No inventes detalles. Indica ambigüedades y atribuye opiniones al autor. En preguntas y tarjetas conserva respuesta extractiva, timestamp y fragmento fuente; nunca uses respuestas de relleno.

## Decision Gates

| Situación | Acción |
|---|---|
| Falta ID, URL o ruta | Pregunta primero. Si necesita elegir, usa `python app.py list` y muestra ID y título. Si está vacía, solicita una URL. Confirma los títulos ambiguos. |
| Video guardado | Reutiliza sus materiales sin volver a descargarlo. |
| URL nueva sin preferencia de guardado | Aclara si quiere resumen temporal, resumen guardado o solo guardar materiales. |
| Consulta temporal | Usa `python app.py "URL" --temporary` y limita la salida consultada. El comando limpia sus archivos al terminar: no busques después el video en la biblioteca ni lo guardes sin permiso. |
| Guardar | Usa `python app.py "URL"`. Si solo pidió guardar, confirma la ruta y termina. |

## Execution Steps

Para materiales guardados, parte de `data/videos/VIDEO_ID/` o de la ruta indicada. **Detente cuando puedas responder con evidencia suficiente**; los niveles no son una lista obligatoria.

1. Identifica título, canal e idioma en los campos pertinentes de `info.json`.
2. Para una visión general, consulta ideas y encabezados de `summary.md`. En directos largos, selecciona bloques de distintas partes del video.
3. Si falta contexto, elige `study-guide.md` para repaso, `concepts.md` para términos o `tools.md` para herramientas. No abras los tres por defecto.
4. Para verificar una afirmación dudosa o un ejemplo concreto, busca el término en `transcript.txt` con contexto limitado. Si no hay evidencia suficiente, declara el límite.

## Output Contract

Usa por defecto «Resumen — título», una introducción breve, secciones temáticas, conceptos clave con definiciones sencillas y «En una frase». Conserva términos técnicos, explica la jerga y elimina saludos, bromas, repeticiones y ruido. Añade timestamps solo cuando ayuden. Si procede, ofrece un único siguiente paso: glosario, preguntas, tarjetas, mapa mental o guía práctica.

## References

[Uso del CLI](../../../README.md#uso) si necesitas comprobar opciones.
