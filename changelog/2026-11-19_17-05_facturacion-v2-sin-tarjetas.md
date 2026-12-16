# Facturación: propuesta v2 sin tarjetas

**Fecha:** 2026-11-19 17:05
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La v2 de Facturación** está en la página «12-facturacion (propuesta)», a la derecha de la v1:
  sección `3825:549`, frame `3825:550`.
  - **Sin tarjetas:** se quitaron las tarjetas de cabecera morada. Cada apartado lleva el título de
    sección de Preguntas frecuentes (`mp/section-heading`), con la frase del PDF como descripción.
  - **«Información importante»:** pasa de aviso a tercer apartado, con su título y sus dos párrafos.
  - **La cuadrícula de datos** ocupa ahora todo el ancho.
  - **Anotaciones:** las mismas 10 de la v1, fuera de la página, con sus líneas.
- **La v1 no se tocó.**
- **Cómo se comprobó:**
  - con capturas;
  - con un script que no encontró hijos que se salen de su contenedor ni anotaciones encimadas.
- **Abierto:** en la página 12, las migas de la v1 y la v2 perdieron otra vez el nivel «Servicio al
  cliente». No se repusieron hasta saber si alguien las está cambiando a propósito.

## Qué se modificó

- `Footer/15-facturacion-v2.md` (nuevo).
- `Footer/README.md`: estado y tabla de archivos.

## Por qué

Alan vio la v1 y le parecieron bien las tarjetas, pero pensó que no correspondían a esta sección. Pidió
quitarlas y hacer una propuesta nueva.

**Ajuste del mismo día (Alan):**
- **Margen interno:** los cuadros de teléfono y WhatsApp tienen ahora 32 px entre el borde y el
  contenido (token `spacing/32`); antes tenían 16.
- **Anotaciones:** se rehicieron para que sus líneas sigan llegando a su sitio (grupo `3830:656`).
- **La v1:** su sección ya no está en la página 12. No la quitó esta sesión y no se repuso.
