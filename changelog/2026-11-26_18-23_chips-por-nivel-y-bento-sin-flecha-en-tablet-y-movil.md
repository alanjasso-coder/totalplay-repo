# Chips por nivel y bento sin flecha en tablet y móvil (Bebés y Belleza)

**Fecha:** 2026-11-26 18:23
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se aplicaron las dos correcciones de la sesión «Navegación y diseño del marketplace» del 26 nov
(`transcripciones_sesiones/Navegación y diseño del marketplace Transcript.txt`) con Jorge, Jess y Beto.

**1. Color de los chips según el nivel.** Es la regla que explicó Jess y que Alan confirmó en la sesión:
- **Nivel 1:** sin chips.
- **Nivel 2:** los chips toman el color del evento. Hoy es el Buen Mes, en rojo.
- **Nivel 3 en adelante:** toman el color de la categoría. Lo decide marketing, con colores recomendados que
  pasen accesibilidad.

Aplicado así:
- **Nivel 2 de Bebés y de Belleza:** los chips pasan al rojo del evento, el mismo de Moda en el archivo de
  Jess. Antes iban en aqua y en frambuesa.
  - Bebés: `51:20328`, `74:25360` y `82:27654`.
  - Belleza: `63:22007`, `85:29310` y `85:33959`.
- **Nivel 3 de Belleza (Rostro):** se queda en frambuesa (`#a80053`), el color de la categoría.
- **Nivel 3 de Bebés:** Biberones no lleva chips. El aqua (`#007085`) queda reservado para cuando un
  nivel 3 de Bebés los tenga.

**2. Bento de «Imperdibles» sin flecha en tablet y móvil.**
- **Lo acordado:** Jess acordó que la flecha se queda en escritorio y se quita en tablet y móvil. En su
  lugar se deja ver un fragmento de la siguiente tarjeta, para que se entienda que el carrusel se desliza.
- **Dónde:** en los niveles 1 y 2 de Bebés y Belleza, en tablet y móvil (8 frames).
- **Qué cambió:**
  - se quitó la flecha, incluida la que se había agregado dentro del nivel 2 en móvil;
  - se sumó una tercera tarjeta con el tercer producto de «Imperdibles» de escritorio;
  - las tarjetas bajaron de ancho: 200 px en tablet y 150 px en móvil;
  - la fila queda alineada a la izquierda y recortada en el borde del módulo, así que la tercera tarjeta se
    asoma unos 65 px en tablet y 46 px en móvil.
- **Lo que vino detrás:** el bento quedó más bajo (31 px en tablet y 21 px en móvil), y lo de abajo se subió
  para conservar los espacios.
- **Escritorio:** sin cambios. Conserva sus 4 productos y la flecha.

**Lo que ya estaba resuelto:** Jess dijo que en Bebés tablet los textos de los filtros se veían raros, y
Jorge pidió revisar la alineación de los filtros del menú lateral. Eso se corrigió a las 17:32
(`2026-11-26_17-32_arbol-tablet-con-el-estilo-de-jess.md`).

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`:
  - chips: 6 frames de nivel 2 de Bebés y Belleza (escritorio, tablet y móvil);
  - bento: 8 frames tablet y móvil de los niveles 1 y 2.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

En la sesión, Jorge pidió que Alan y Jose ajustaran estos detalles en sus categorías el mismo día.

**Pendiente:**
- **Plantillas de Jess:** su tablet y su móvil todavía traen la flecha. Beto lo ajustó en sus archivos.
- **Correcciones contra el Excel y el Shop:** siguen sin aplicarse.
