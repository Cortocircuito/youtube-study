# Trabajo pendiente

Este archivo es la lista única de prioridades. El funcionamiento actual está en el [README](README.md) y las decisiones técnicas en [arquitectura](docs/architecture.md).

## Siguiente entrega: biblioteca y progreso de estudio

- Filtrar `list` por canal, herramienta, concepto extraído y estado manual.
- Permitir marcar videos como pendientes, en estudio o completados.
- Preservar el progreso al reanalizar o reconstruir el índice y mantener compatibilidad con bibliotecas existentes.

Ejecución por fases: [plan activo](.pi/plans/2026-09-20-filtros-biblioteca-progreso-estudio.md).

## Después

1. Proteger subtítulos válidos ante descargas fallidas, especialmente con `--force-download`. Los reintentos ya existen; queda diseñar y probar la preservación de archivos, sin confundirla con el staging de los artefactos.
2. Mejorar separación de párrafos con fixtures variados de captions automáticos y evidencia extractiva intacta.
3. Ampliar cobertura de ramas de biblioteca y metadata manteniendo el umbral global actual del 88 %.

Cada entrega tendrá un plan detallado cuando se aborde, no fases duplicadas en varios documentos.

## Evaluación humana independiente

Completar la anotación de los tres videos de `quality/long_video_sample.v1.json` según [el procedimiento de calidad](docs/quality.md#evaluación-de-videos-largos). No usar resultados del analizador como referencia humana.

Esta tarea no bloquea filtros ni otras mejoras técnicas. Antes de generalizar resultados, ampliar la variedad de dominios de la muestra.

## Ideas futuras, sin compromiso de implementación

- Exportación PDF.
- Whisper opcional.
- Búsqueda semántica local.
- Interfaz web o gráfica.
- Ollama como proveedor opcional, conservando el flujo heurístico local y sin enviar contenido a servicios externos por defecto.
