# Reescribir design-system.md con tokens y componentes reales de Figma (API REST)

**Fecha:** 2026-09-26 19:28
**Tipo:** Configuración / Documentación
**Requisitos:** Ninguno (fundamento técnico, no cierra un requisito de negocio)

## Qué se hizo

Se generó un token personal de Figma (guardado en `.env.local`, ignorado por git) y se usó la API
REST de Figma (no el MCP, que sigue limitado por asiento/plan) para consultar directamente dos
archivos fuente:

- `tp-foundations` (`ecdaaD2VkGjvYb2TuXm5ss`) — tokens de diseño: 9 familias de color + neutrales
  + semánticos con escala completa (100-1000), tipografía (familia, tamaños, pesos, line-height),
  border-radius, border-width, opacity, blur y shadow, todos con valores reales en px/hex.
- `tp-design-system` (`J0tvhyTKbjPl4C2H1QDMSo`) — librería de componentes: 76 componentes reales
  organizados en 5 categorías (NAVIGATION, DATA ENTRIES, DATA DISPLAYS, FEEDBACK, OS). Se
  documentó a detalle el componente `button` (36 variantes) como primer caso, confirmando que usa
  variables reales (no valores fijos) para padding, radio, fills y strokes.

También se revisó `tp-file-system` (`vnSVFID7ahY9Ykzy71IHNP`) — es solo organización interna del
Figma (covers, títulos, anotaciones), sin relevancia para el producto.

## Qué se modificó

`docs/design-system.md` reescrito casi por completo:
- Paleta de colores: tabla completa real (antes solo 4 escalones por familia, ahora 10).
- Resueltas 3 ambigüedades que venían de los PDFs de marca: blanco oficial es `#fcfcfc` (no
  `#ffffff`), negro base es `neutral-1000 #141414` (no `#121212`), y se descarta el "segundo
  bloque de swatches sin nombre" — no existe en el archivo real.
- Tipografía: corregido a **una sola familia, Manrope** (Montserrat no está en los tokens reales
  del producto, aunque aparecía como candidata en el deck de marca). Añadidas escalas reales de
  tamaño, peso y line-height.
- Nueva subsección "Tokens de superficie y forma": border-radius, border-width, opacity, blur y
  shadow con valores reales — antes todo esto estaba marcado "no especificado".
- Espaciado y grid: añadidos los 3 breakpoints confirmados con negocio (768/1024/1280) y la
  escala real de `sizing`.
- Componentes definidos: índice completo de 76 componentes + detalle real del componente `button`.
- Aclarado en "Fuente de verdad" que el documento es la referencia única para todo el proyecto,
  no específica de ningún flujo, y que se extiende progresivamente.

## Por qué

El documento tenía más de una decena de puntos marcados "por definir" o con ambigüedad sin
resolver, heredados de extraer contenido de PDFs de marca en vez del archivo Figma real. Con
acceso de solo lectura a la API REST de Figma (separada del MCP, que sigue bloqueado por
asiento/plan Starter), fue posible resolver la mayoría de esos huecos con datos reales antes de
empezar a construir cualquier pantalla — evita que el equipo construya sobre valores aproximados
que luego haya que corregir.
