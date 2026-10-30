---
title: "Filtros de biblioteca y progreso de estudio"
status: draft
created: "2026-09-20T19:38:41.135Z"
updated: "2026-10-30T23:43:00.735Z"
type: feature
---

## Objetivo

Implementar filtros de biblioteca y progreso manual de estudio. Este es el único plan de ejecución activo; el resto de prioridades está en [PLAN.md](../../PLAN.md).

## Decisiones y límites

- Temas basados en conceptos extraídos, no etiquetas manuales ni búsqueda por título.
- Estados manuales: `pending`, `in_progress`, `completed`; analizar o exportar no implica haber estudiado el video.
- Mantener compatibilidad de bibliotecas existentes y lecturas sin escritura ni reparación.
- La anotación humana de videos largos es independiente y no bloquea este plan.
- No incluir cambios de descarga, párrafos ni nuevas dependencias.

## Fase 1 — Contrato de datos y progreso manual

1. Definir campos de conceptos y progreso, defaults compatibles y validación. Revisar si hace falta versión de esquema de biblioteca sin confundirla con la versión de artefactos.
2. Añadir pruebas de entradas antiguas, estados inválidos y conservación de campos.
3. Implementar actualización explícita de progreso y su comando CLI; ninguna lectura debe escribir.
4. Conservar el progreso durante `study`, `analyze` y `rebuild-library` cuando exista una entrada previa válida. Un índice perdido o corrupto puede impedir recuperarlo: documentar esa limitación.
5. Ejecutar `./scripts/check.sh` y revisar mensajes y compatibilidad.

Criterio: el usuario puede cambiar progreso explícitamente y las actualizaciones posteriores no lo reinician.

⏸️ PAUSA — Revisar contrato y comando antes de añadir filtros.

## Fase 2 — Indexación de conceptos y filtros

1. Añadir pruebas de indexación desde resultados de análisis y `concepts.json` durante reconstrucción, sin leer transcripciones para reconstruir el índice; definir fallback ante artefactos ausentes o inválidos.
2. Implementar indexación en `study`, `analyze` y `rebuild-library`, preservando progreso manual.
3. Definir y probar coincidencia textual y combinación de opciones repetidas (OR dentro de un filtro y AND entre filtros); revisar normalización y coincidencia exacta o parcial antes de implementar.
4. Añadir filtros de canal, herramienta, concepto y estado a `list`, conservando el orden y distinguiendo biblioteca vacía de ausencia de coincidencias.
5. Ejecutar pruebas de CLI, combinaciones y compatibilidad, y `./scripts/check.sh`.

Criterio: filtros combinables sin escrituras durante consultas, indexación compatible y manejo explícito de datos incompletos.

⏸️ PAUSA — Revisar resultados con fixtures pequeños.

## Fase 3 — Documentación y cierre

1. Documentar comandos, coincidencias, estados y regeneración del índice en el README.
2. Revisar que arquitectura describe los nuevos campos y sus límites de recuperación sin duplicar el roadmap.
3. Ejecutar `./scripts/check.sh`, revisar diff y confirmar que no se incorporaron datos reales.
4. Preparar commit de funcionalidad con pruebas y documentación; verificar CI tras su publicación autorizada.
5. Retirar del roadmap lo completado y cerrar este plan solo con verificación satisfactoria.

Criterio: CLI documentado, validación local y CI correctas, plan sin tareas pendientes.

⏸️ PAUSA FINAL — Revisar entrega antes de abrir otro plan.