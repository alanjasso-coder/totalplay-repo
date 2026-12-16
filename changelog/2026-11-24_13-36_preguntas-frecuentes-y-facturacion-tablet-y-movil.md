# Preguntas frecuentes y Facturación: tablet y móvil

**Fecha:** 2026-11-24 13:36
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

En el archivo «Marketplace páginas del footer» (`aXlxq4hu8Uh657I8jMao3l`):
- **Preguntas frecuentes:** tablet 744 (`59:632`) y móvil 440 (`59:1626`).
  - Los atajos bajan a varios renglones.
  - Sus «Scroll to» se reasignaron a los grupos de cada versión.
- **Facturación v2:** tablet 744 (`60:559`) y móvil 440 (`60:1505`).
  - Los datos van en una columna.
  - Las tarjetas de teléfono y WhatsApp van una debajo de la otra.
- **Cortes:** los mismos que Métodos de pago v6 y las páginas de Beto:
  - navbar y footer por dispositivo;
  - márgenes de 119 y 24 px;
  - fila de lectura en dos renglones;
  - títulos lg en tablet y sm en móvil.
- **Cómo se comprobó:**
  - con capturas;
  - con un script que no encontró contenido recortado ni textos de alto fijo.

## Qué se modificó

- `Footer/12-preguntas-frecuentes-v1.md` y `Footer/15-facturacion-v2.md`: sección «Tablet y móvil».
- `Footer/README.md`: estado del archivo de las páginas del footer.

## Por qué

Alan pidió seguir con las versiones responsive de las dos páginas que faltaban.
