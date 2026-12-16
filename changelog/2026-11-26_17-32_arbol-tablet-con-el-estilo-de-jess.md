# Árbol de categorías en tablet con el estilo de Jess (Bebés y Belleza)

**Fecha:** 2026-11-26 17:32
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**La crítica de Alan:** el árbol del menú lateral en tablet se veía raro y no parecía de Jess. Las
subcategorías iban con flecha y recortadas a unos 8 caracteres («Accesori…», «Esteriliz…»), y la categoría
actual llevaba flecha.

**De dónde venía:** ese estilo salía de los niveles 1 y 2 tablet de Jess, que traen las filas de escritorio
apretadas. Su árbol de Ropa (nivel 3 tablet) usa otro estilo:
- **Título «Categoría»:** negrita a 18 px.
- **Niveles de arriba:** con flecha de regreso («‹ Moda», «‹ Mujer»).
- **Categoría actual:** en seminegrita y sin flecha.
- **Subcategorías:** texto normal de 16 px, sin flecha y sin recortar. Si no caben, pasan a una segunda
  línea.
- **Sangría:** 16 px por nivel.

**Qué se cambió:** el árbol de los niveles 1 y 2 de tablet se reemplazó por una copia del árbol de Ropa, con
las categorías de cada página:
- **Nivel 1:** «‹ Bebés» o «‹ Belleza e higiene» en negrita, como el «‹ Moda» del nivel 1 de Jess, y debajo
  sus subcategorías sin flecha.
- **Nivel 2:** «‹ Bebés» o «‹ Belleza e higiene»; la categoría actual en seminegrita y sin flecha; debajo sus
  subcategorías.
- **Nivel 3 de Belleza (Rostro):** ya usaba el árbol de Ropa. Solo se quitó el recorte de una línea que se
  había puesto antes.
- **Nivel 3 de Bebés:** sin cambios. Ya usa el árbol del último nivel de Jess.

**Filtros:** en los 6 frames tablet, las filas ahora ocupan el ancho del menú lateral, así que las etiquetas
largas pasan a otra línea. Antes, «NYX Professional Makeup» se cortaba en el borde.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`:
  - árbol: Bebés tablet `74:23542` y `74:25360`; Belleza tablet `85:27492`, `85:29310` y `85:31070`;
  - filas de filtros: los 6 frames tablet.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan revisó el árbol de Bebés tablet contra el de Ropa de Jess y pidió alinearlo.

**Pendiente:** confirmar con Jess cuál estilo es el canónico para tablet. Sus propios niveles 1 y 2 tablet
siguen con flechas y nombres recortados.
