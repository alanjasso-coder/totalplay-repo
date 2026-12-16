# Verificación del footer: no hay un séptimo PDF

**Fecha:** 2026-11-19 17:10
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

Alan compartió el reparto de las seis secciones en PDF y pidió buscar una más que no estuviera en la
lista. Se revisó el sitio publicado.
- **No hay un séptimo PDF.**
  - El footer y el código del sitio solo usan las seis rutas de `documentos/`.
  - Las páginas legales no enlazan ni incrustan PDF.
  - Ninguno de los 30 nombres posibles que se probaron en `/documentos/` es un PDF.
- **La sección que falta en el reparto** es el **Aviso de privacidad**: una página con texto, no un
  PDF, y todavía con el aviso de TP GO (F-19).
- **Lo único nuevo en el footer:** el icono de WhatsApp ya enlaza a `wa.me/5215566110060`.

## Qué se modificó

- `Footer/03-hallazgos.md`: «Verificación del 19 nov» y un cambio en F-06.
- `Footer/01-inventario.md`: «Verificación del 19 nov».
- `Footer/README.md`: el reparto de los PDF y lo que falta en él.

## Por qué

Para cerrar la lista de secciones del footer que hay que rediseñar y ver quién lleva cada una.
