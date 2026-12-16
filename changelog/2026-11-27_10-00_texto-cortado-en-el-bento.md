# Texto cortado en el bento de «Imperdibles» (Bebés y Belleza)

**Fecha:** 2026-11-27 10:00
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Revisión.** Alan preguntó si las correcciones de la sesión del 26 nov y la de los filtros estaban hechas en
Bebés y en Belleza, «sobre todo lo que desaparece». Se comprobó el estado real de los 18 frames de escritorio,
tablet y móvil, y se buscó todo el texto que se corta con puntos suspensivos.

**Ya estaba hecho** (`2026-11-26_18-23_chips-por-nivel-y-bento-sin-flecha-en-tablet-y-movil.md` y
`2026-11-26_18-57_filtros-del-menu-lateral-acoplados-al-panel.md`):
- **Flecha del bento:** no está en ninguno de los 8 frames de tablet y móvil. Sigue en escritorio, en los
  niveles 1 y 2.
- **Tarjeta asomada:** 3 tarjetas con recorte en los 8 frames, de 200 px en tablet y 150 px en móvil.
- **Chips del nivel 2:** en el rojo del evento en los 6 frames. Rostro, en frambuesa.
- **Filtros:** ninguna etiqueta sale del panel en las 12 páginas de escritorio y tablet.

**Lo que se encontró cortado y se corrigió:** los nombres de producto del bento.
- **Bebés móvil:** al bajar las tarjetas a 150 px, «Pañales Huggies Supreme» y «Carriola Travel System Ana»
  se cortaban.
- **Belleza:** el nombre completo del Shop es muy largo («Tonymoly Glow Box Kit De Skincare Coreano Con 24
  Productos…»), y se cortaba en escritorio, tablet y móvil.

**Qué se cambió:**
- **Tablet y móvil:** el nombre del bento puede ocupar hasta 2 líneas. Donde crece, el contenido de abajo
  baja 20 px. Aplica a las 3 tarjetas de los niveles 1 y 2 de Bebés y Belleza.
- **Nombres cortos en Belleza nivel 1** (los 4 productos del bento, en escritorio, tablet y móvil), como los
  de Jess: Perfume Kenzo Flower, Plancha BaBylissPRO, Glow Box Tonymoly y Kit capilar Oya Velvet. El producto,
  el precio y la foto son los mismos.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`: bento de 8 frames de tablet y móvil, y de Belleza nivel 1 en escritorio.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió revisar a detalle que el texto no se desborde ni desaparezca en Bebés y Belleza.

**Pendiente, para decidir:** los nombres de producto de la cuadrícula y de los carruseles se cortan en 2
líneas con puntos suspensivos. Es el comportamiento de la tarjeta de Jess y es habitual en tiendas. En Belleza
afecta a nombres largos del Shop (unos 10 en la cuadrícula del nivel 1 de escritorio y 9 en los carruseles).
En Bebés solo un caso en escritorio, pero 22 en la cuadrícula del móvil. Si se prefiere que no se corte
ninguno, hay que redactar nombres cortos, como se hizo en el bento.
