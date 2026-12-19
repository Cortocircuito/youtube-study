# Trabajo pendiente

**Siguiente paso:** revisar el contrato de progreso publicado en `c8950df` antes de iniciar la [fase 2: filtros](#fase-2--indexación-de-conceptos-y-filtros). Consultar solo [decisiones y límites](#decisiones-y-límites) y la fase correspondiente hasta su pausa. Para otras prioridades, ir a [Después](#después).

## Siguiente entrega: biblioteca y progreso de estudio

- Filtrar `list` por canal, herramienta, concepto extraído y estado manual.
- Permitir marcar videos como pendientes, en estudio o completados.
- Preservar el progreso al reanalizar o reconstruir el índice y mantener compatibilidad con bibliotecas existentes.

Este documento reúne prioridades y ejecución; no se mantiene otro plan activo en `.pi/plans/`.

### Decisiones y límites

- Temas basados en conceptos extraídos, no etiquetas manuales ni búsqueda por título.
- Estados manuales: `pending`, `in_progress`, `completed`; analizar o exportar no implica haber estudiado el video.
- Mantener compatibilidad con bibliotecas existentes y lecturas sin escritura ni reparación.
- La anotación humana de videos largos es independiente y no bloquea esta entrega.
- No incluir cambios de descarga, párrafos ni nuevas dependencias.

### Fase 1 — Contrato de datos y progreso manual

1. Definir campos de conceptos y progreso, defaults compatibles y validación. Revisar si hace falta versión de esquema de biblioteca sin confundirla con la versión de artefactos.
2. Añadir pruebas de entradas antiguas, estados inválidos y conservación de campos.
3. Implementar actualización explícita de progreso y su comando CLI; ninguna lectura debe escribir.
4. Conservar el progreso durante `study`, `analyze` y `rebuild-library` cuando exista una entrada previa válida. Un índice perdido o corrupto puede impedir recuperarlo: documentar esa limitación.
5. Ejecutar `./scripts/check.sh` y revisar mensajes y compatibilidad.

Criterio: el usuario puede cambiar progreso explícitamente y las actualizaciones posteriores no lo reinician.

**Pausa:** revisar contrato y comando antes de añadir filtros.

### Fase 2 — Indexación de conceptos y filtros

1. Añadir pruebas de indexación desde resultados de análisis y `concepts.json` durante reconstrucción, sin leer transcripciones para reconstruir el índice; definir fallback ante artefactos ausentes o inválidos.
2. Implementar indexación en `study`, `analyze` y `rebuild-library`, preservando progreso manual.
3. Definir y probar coincidencia textual y combinación de opciones repetidas (OR dentro de un filtro y AND entre filtros); revisar normalización y coincidencia exacta o parcial antes de implementar.
4. Añadir filtros de canal, herramienta, concepto y estado a `list`, conservando el orden y distinguiendo biblioteca vacía de ausencia de coincidencias.
5. Ejecutar pruebas de CLI, combinaciones y compatibilidad, y `./scripts/check.sh`.

Criterio: filtros combinables sin escrituras durante consultas, indexación compatible y manejo explícito de datos incompletos.

**Pausa:** revisar resultados con fixtures pequeños.

### Fase 3 — Documentación y cierre

1. Documentar comandos, coincidencias, estados y regeneración del índice en el README.
2. Revisar que arquitectura describe los nuevos campos y sus límites de recuperación sin duplicar el roadmap.
3. Ejecutar `./scripts/check.sh`, revisar diff y confirmar que no se incorporaron datos reales.
4. Preparar commit de funcionalidad con pruebas y documentación; verificar CI tras su publicación autorizada.
5. Retirar de este documento lo completado y cerrar el plan solo con verificación satisfactoria.

Criterio: CLI documentado, validación local y CI correctas, plan sin tareas pendientes.

**Pausa final:** revisar entrega antes de abrir otro plan.

## Después

1. Proteger subtítulos válidos ante descargas fallidas, especialmente con `--force-download`. Los reintentos ya existen; queda diseñar y probar la preservación de archivos, sin confundirla con el staging de los artefactos.
2. Mejorar separación de párrafos con fixtures variados de captions automáticos y evidencia extractiva intacta.
3. Ampliar cobertura de ramas de biblioteca y metadata manteniendo el umbral global actual del 88 %.

Cada entrega tendrá sus fases aquí cuando se aborde, sin duplicarlas en otros documentos.

## Evaluación humana independiente

Completar la anotación de los tres videos de `quality/long_video_sample.v1.json` según [el procedimiento de calidad](docs/quality.md#evaluación-de-videos-largos). No usar resultados del analizador como referencia humana.

Esta tarea no bloquea filtros ni otras mejoras técnicas. Antes de generalizar resultados, ampliar la variedad de dominios de la muestra.

## Ideas futuras, sin compromiso de implementación

- Exportación PDF.
- Whisper opcional.
- Búsqueda semántica local.
- Interfaz web o gráfica.
- Ollama como proveedor opcional, conservando el flujo heurístico local y sin enviar contenido a servicios externos por defecto.
