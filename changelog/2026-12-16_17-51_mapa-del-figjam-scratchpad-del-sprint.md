# Mapa para ordenar el FigJam «Scratchpad del sprint»

**Fecha:** 2026-12-16 17:51
**Tipo:** Documentación
**Requisitos:** Ninguno (cambio interno de documentación)

## Qué se hizo

Alan pidió ordenar el FigJam «Scratchpad del sprint» y se acordó empezar por un mapa en el repo, antes de mover nada en el tablero.
Se descargó el tablero completo con el acceso de Figma (unos 1.3 millones de caracteres) y se analizó su estructura:

- **65 secciones de primer nivel** (160 contando las anidadas), cada una con su ID, posición, tamaño y conteo de elementos.
- Cada sección tiene una **zona destino propuesta**, un **nombre propuesto** y un nivel de **confianza**: 26 Alta, 28 Media y 11 Baja.
  Las zonas siguen la lógica del repo: 00 Índice, 01 Planeación semanal, 10 a 70 por etapa del recorrido, 80 Histórico, 90 En pausa,
  RF Referencia, DU Duplicados y versiones anteriores, PC Por clasificar.
- Hallazgos que cambian lo que se dijo antes en la conversación: las dos pruebas de compra de TPGO **no son duplicadas** (son de nuevo
  cliente y de cliente Telco), y «week 7 a 11» ya pasó, así que la zona 01 es una planeación por semanas y no «esta semana».
- El mapa lista siete **decisiones por confirmar** (Préstamo en 30 o 40, el login de octubre, la «Auditoria DIC 2026», cuál copia de
  «NOTION backlog» se conserva, dos secciones de contenido desconocido, secciones casi vacías y qué hacer con las versiones anteriores)
  y los 156 stickies sueltos que no pertenecen a ninguna sección.
- **No se modificó el tablero.** El mapa es una propuesta y dice cómo se aplicaría: guardar una versión del archivo, avisar a Jess,
  mover (no copiar) las secciones para conservar sus IDs, renombrar y armar el índice.

## Qué se modificó

- Nuevo: `docs/figjam-scratchpad-mapa.md`.
- `docs/README.md`: una fila nueva para el documento.
- Sin tocar: el FigJam, `CLAUDE.md` y el resto de `docs/`.

## Por qué

El tablero junta tres épocas de trabajo en un lienzo de unos 133 mil × 118 mil px: el rediseño de la app (en pausa), el login y los
sellers de octubre y noviembre, y el trabajo de diciembre, que queda a más de 100 mil px del origen. Es difícil de recorrer para el
equipo y mezcla duplicados, versiones y nombres con errata. Mover secciones en un tablero compartido no se puede deshacer con
facilidad, así que primero se revisa el mapa con Alan.

## Límite

No se leyó el contenido completo de cada sección. La zona sale del nombre, de la posición y de lo que ya documenta el repo; las 11
de confianza Baja están marcadas para confirmar.
