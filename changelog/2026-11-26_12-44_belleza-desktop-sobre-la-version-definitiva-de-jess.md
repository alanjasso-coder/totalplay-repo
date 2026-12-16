# Belleza en escritorio rehecha sobre la versión definitiva de Jess

**Fecha:** 2026-11-26 12:44
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Lo que se aplicó:** Belleza en escritorio pasa a la versión definitiva de Jess (sección «Caso de uso DESK
Jess MODA», `49:18366`), con los mismos ajustes que Bebés
(`2026-11-26_12-19_bebes-desktop-sobre-la-version-definitiva-de-jess.md`).

**Cómo se armó:** los niveles se copiaron de los frames de Jess, y encima se puso el contenido real de
Belleza: productos del Shop, precios, fotos, banners, tiendas y marcas.

**Diferencia con Bebés en el nivel 3.** En el Excel, Rostro tiene 9 hijas, así que no es la última
categoría. Por eso usa el nivel 3 de Jess (Ropa), con descripción, árbol con hijas y chips, y no la página
de resultados que usa Biberones y tetinas. Belleza queda en 3 niveles, como Bebés.

| Belleza | Diseño de Jess | Frame |
|---|---|---|
| 1 · Belleza e higiene | Nivel 1 | `63:20192` |
| 2 · Maquillaje | Nivel 2 | `63:22007` |
| 3 · Rostro | Nivel 3 | `63:23468` |

**Ajustes, los mismos de Bebés:**
- **Pestañas:** las mismas en los 3 niveles: Belleza e higiene, Maquillaje, Cuidado facial, Cuidado del
  cabello, Perfumes y Manicure y pedicure.
- **Árbol del Excel:**
  - nivel 1: las 13 subcategorías;
  - nivel 2: Corporal, Labios, Ojos y Rostro;
  - nivel 3: ‹ Belleza e higiene › Maquillaje › Rostro, con sus 9 hijas.
- **Filtros: 6 cajas por nivel, adaptadas a belleza.** Son propuestas de diseño:
  - nivel 1: Precio, Marcas, Envío, Tipo de piel, Público y Características;
  - nivel 2: Precio, Marcas, Envío, Tono de piel, Color y Acabado;
  - nivel 3: Precio, Marcas, Envío, Tono de piel, Cobertura y Acabado.
  Las marcas son las del Shop.
- **Encabezados:** Maquillaje y Rostro llevan descripción de dos líneas, como la de Jess. Entre el
  encabezado y el contenido quedan 40 px.
- **Bento de «Imperdibles»:** 4 productos y la flecha de Jess, en los niveles 1 y 2. En el nivel 2 quedan
  los 4 primeros de los 6 que tenía.
- **Banner del nivel 1:** el de Belleza, con texto editable y subtítulo.
- **Patrocinado del nivel 1:** pasa al 3.er lugar. En el nivel 1 de Jess estaba en el 4.º; en sus niveles
  2 y 3 ya va en el 3.º.
- **Menú principal:** «Tecnología» queda desactivada.
- **Chips:**
  - **Contenido:** en el nivel 2, Ojos, Labios, Rostro y Corporal; en el nivel 3, 8 de las 9 hijas de
    Rostro.
  - **Acomodo:** alineados a la izquierda y con desplazamiento horizontal. En el nivel 3 se alinearon con
    la columna (x 340), porque en el frame de Jess estaban en x 321.
- **Color de categoría de los chips** (lo pidió Jess en Slack):
  - **Color:** frambuesa `#a80053` (pink-800 de la paleta), con texto blanco. Remite a labial y no se
    confunde con el rojo de Moda, el aqua de Bebés ni el magenta y el morado de las otras categorías.
  - **Contraste:** 7.3:1.
  - **Dónde se aplicó:** escritorio (niveles 2 y 3), y tablet y móvil (nivel 2).
- **Árbol del nivel 3:** el contenedor de Jess tenía alto fijo para 25 hijas. Con 9 quedaba un hueco antes
  de los filtros, así que ahora se ajusta al contenido. Se revisaron los 6 frames nuevos de Bebés y Belleza
  y ya no queda ninguno con ese problema.

**Versión anterior.** Los frames anteriores de Belleza no se borraron. Están en la sección «Caso de uso
DESK · Belleza versión anterior (25 nov)» (`63:20191`), arriba de la de escritorio. Ahí también está el
nivel 1 del 24 nov. Se pueden borrar cuando el equipo lo apruebe.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - sección `11:11453`: tres frames nuevos, y la sección se amplió;
  - sección nueva `63:20191` con los frames anteriores;
  - chips de `41:10518` y `41:12112`.
- La sección de Jess no se modificó.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió seguir con Belleza una vez que Bebés quedara estable.

**Pendiente:**
- **Tablet y móvil de Belleza y de Bebés:** siguen la versión anterior de Jess.
- **Filtros:** validar con el equipo los filtros propuestos. Sale del Shop solo Marcas; Precio y Envío son
  los de Jess.
