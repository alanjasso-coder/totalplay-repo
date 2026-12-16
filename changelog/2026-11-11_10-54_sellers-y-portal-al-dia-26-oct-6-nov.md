# Sellers y portal: docs al día con las sesiones del 26 oct al 6 nov

**Fecha:** 2026-11-11 10:54
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

La documentación recoge lo acordado en las sesiones del 26 de octubre al 6 de noviembre, que hasta
ahora solo estaban en las transcripciones de `Sellers/TRANSCRIPCIONES/`. Esas sesiones son la de
Odilia, las revisiones diarias del portal, los dailies y la revisión con TI del 6 nov. Antes de
escribirlos, se comprobaron contra las transcripciones los acuerdos clave: el rechazo de la cuenta
temprana, el de la Constancia, las comisiones, el contrato único y el plazo de los correos.

- **Nuevo seguimiento del frente de sellers**, `docs/sellers.md`, con:
  - alcance y quién decide qué;
  - reglas de negocio ya cerradas: modalidades, comisiones, columna fija del proceso, identidad
    por correo, catálogo al final y tienda oficial;
  - decisiones sobre el registro;
  - una tabla de propuestas rechazadas, para no volver a proponerlas;
  - estado por entregable: landing, correos, wireframes e inventario de componentes;
  - pendientes con su dueño;
  - dónde vive cada pieza en Figma, FigJam y Notion, y las fuentes con sus fechas.
- **Roadmap:**
  - quién dirige desde el 3 nov;
  - prioridades con su estado al 9 nov;
  - acuerdos de categoría, tienda, filtros y PDP, y la etiqueta «promo exclusiva»;
  - fechas nuevas;
  - "Lo que NO se sabe" al día, con los dos puntos de sellers que ya se resolvieron;
  - estado de los tres frentes de Alan.
- **Notas al inicio de dos análisis de `Sellers/`:**
  - en la comparación dev vs v2 del 28 oct, qué pasó con cada petición a TI;
  - en la investigación de Mirakl, la corrección «tienda ≠ RFC» que salió de la demo de Endomex.
- **`CLAUDE.md` y README:** descripción, estado actual y la tabla de documentos. Se corrige que el
  documento de dudas de login «trae las respuestas que ya llegaron»: tiene 21 preguntas y ninguna
  respuesta registrada.

## Qué se modificó

- `docs/sellers.md` — **nuevo.**
- `docs/roadmap.md` — "Foco actual":
  - nuevo bloque "Cambios desde el 2026-11-03";
  - prioridades;
  - fechas conocidas;
  - "Lo que NO se sabe";
  - estado de los frentes de Alan.
- `CLAUDE.md` — "Descripción del proyecto" (quién decide, prioridades y estado al 9 nov) y
  "Estructura de carpetas" (`Sellers/` y el documento de dudas).
- `README.md` — estado actual y fila de `docs/sellers.md` en la tabla de documentos.
- `Sellers/comparacion-dev-vs-v2.md` — nota de estado al inicio.
- `Sellers/investigacion-mirakl-onboarding.md` — nota de corrección al inicio.

## Por qué

El roadmap y el changelog se habían quedado en el 27 de octubre, justo antes del tramo con más
decisiones sobre sellers. La entrada del 26 oct ya avisaba que los acuerdos con Odilia no estaban
incorporados. Además, dos documentos de `Sellers/` seguían presentando como vigentes propuestas que
ya se habían rechazado: la cuenta al inicio y el prellenado con la Constancia.

Cualquier sesión que arrancara leyendo `docs/`, como manda `CLAUDE.md`, trabajaba sobre un estado
de hace dos semanas.

**Quedan fuera:**
- Las reglas de "Stack tecnológico" y "Qué NO hacer" de `CLAUDE.md` (Passkeys, OTP), que solo
  aplican a Web Commerce. Retirarlas es otra decisión.
- La higiene de git: commits pendientes, no hay remoto y hay PDFs pesados versionados.
