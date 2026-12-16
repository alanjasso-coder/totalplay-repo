# Métodos de pago v6: tablet y móvil

**Fecha:** 2026-11-24 13:27
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **Las versiones tablet 744** (`56:576`) **y móvil 440** (`56:1523`) de Métodos de pago v6 están en el
  archivo «Marketplace páginas del footer» (`aXlxq4hu8Uh657I8jMao3l`), sección `29:3642`.
- **Cortes:** son los de las páginas de Beto (Envíos, Cambios y devoluciones, Soluciones para
  negocios):
  - navbar y footer en su variante de dispositivo;
  - márgenes de 119 y 24 px;
  - fila de lectura en dos renglones;
  - el título en `mp/section-heading`, lg en tablet y sm en móvil.
- **Cómo se comprobó:**
  - con capturas;
  - con un script que no encontró textos de alto fijo, contenido recortado ni nada más ancho que la
    pantalla.

## Qué se modificó

- `Footer/16-metodos-de-pago-v6.md`: sección «Tablet y móvil».
- `Footer/README.md`: el archivo nuevo de las páginas del footer.

## Por qué

Alan pidió la versión responsive de la v6, coherente con las páginas que ya tienen tablet y móvil.
