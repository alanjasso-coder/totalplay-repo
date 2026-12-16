# Sellers: Paso 3 · Documentos en alta fidelidad y correcciones de los pasos 2 y 3

**Fecha:** 2026-11-23 12:43
**Tipo:** Documentación
**Requisitos:** Ninguno (frente de sellers del portal Marketplace; ver `docs/sellers.md`)

## Qué se hizo

**Paso 3 · Documentos en alta fidelidad.** Se armó en el archivo «Portal de sellers» de Jess
(`0shmpyzTaVEg0duAzKitIF`), página «↳ Happy Path».
- **Dónde:** en la sección `210:500`, que reemplazó al frame vacío `197:4536`, en el mismo lugar.
- **Base:** el Paso 3 de los wireframes de Alan (Prototipo, `15:1097`), con las correcciones de copy
  ya acordadas.
- **Estilo:** sigue al Paso 1 en alta fidelidad de Jess: el header, la barra de pasos lateral (con
  Documentos activo) y la tarjeta de apoyo con ilustración.
- **Pantallas:**
  1. 003.1 Tus documentos · persona física (6).
  2. 003.1b Tus documentos · persona moral (8).
  3. 003.2 Sube un documento, como modal.
  4. 003.2a Revisa este documento, el error.
  5. 003.3 Documento listo.
  6. 003.4 Tus documentos están listos.
  7. 003.5 Enviamos tus documentos a revisión (Revisión activa).
- **Piezas del kit de Beto:**
  - Las publicadas se usan como instancias: botón, íconos de Shop, estilos de texto y variables de
    Foundations.
  - De las que todavía no se publican se hicieron copias locales fieles, marcadas «copia de…»:
    icon-tile, document-row, file-upload y alert-notice. Están en el frame `210:533`, para cambiarlas
    cuando Beto publique.
  - El modal se armó con los tokens de dialog-modal.
- **Prototipo:** lista → modal → documento listo → todos listos → enviado, más el error y el cancelar.
  Su punto de inicio es «Paso 3 · Documentos».
- **Notas:** tres notas con lo pendiente: la lista de documentos, el tiempo de revisión y la vigencia,
  y las piezas sin publicar.

**Correcciones en «↳ Step by step» (wireframes del archivo de Jess):**
- **Paso 3:**
  - las notas ahora dicen 6 y 8 documentos;
  - «Cuando regreses con tu correo y el código» en lugar de «iniciar sesión»;
  - «Salir» en lugar de «Cerrar sesión»;
  - «modalidad» en lugar de «categoría»;
  - tres notas «por decidir».
- **Paso 2:**
  - comisiones por modalidad y el texto nuevo de «varios tipos»;
  - el copy de la Constancia ahora apunta al paso anterior;
  - un solo error en la 2.4a;
  - «Salir» en el header;
  - la 2.3 pasó a la fila principal;
  - se corrigieron las etiquetas que se partían en dos líneas;
  - tres notas, entre ellas la que avisa que las sucursales nuevas y las marcas «Diferente a Dev»
    solo están en los wireframes de Alan;
  - los 19 descartados pasaron a la página nueva «↳ Descartado (referencia)», sin borrarlos.

## Qué se modificó

- Figma «Portal de sellers» (`0shmpyzTaVEg0duAzKitIF`): páginas «↳ Step by step», «↳ Descartado
  (referencia)» (nueva) y «↳ Happy Path».
- Ningún archivo del repo, salvo este registro.

## Por qué

Alan pidió revisar los pasos 2 y 3 que Jess tiene en su archivo y generar la alta fidelidad del
Paso 3 con el UI kit de Beto. Así Jess puede avanzar sin esperar a que el kit se publique.

## Actualización del mismo día: piezas del kit ya publicadas

Beto publicó Shop — Components el 23 nov a las 12:30, y la librería pasó de 8 a 26 componentes.
- **Cambiadas por las del kit:** las copias de icon-tile, file-upload y alert-notice. Fueron 9
  instancias, con su variante, textos e íconos.
- **Borradas:** esas tres copias, que ya no usaba nada.
- **Sigue como copia:** document-row, porque no está en la publicación.
- **El modal:** sigue armado con los tokens de dialog-modal, porque ese componente no tiene espacio
  para la carga de archivo.
