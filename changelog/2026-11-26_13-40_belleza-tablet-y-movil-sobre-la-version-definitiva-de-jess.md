# Belleza en tablet y móvil sobre la versión definitiva de Jess

**Fecha:** 2026-11-26 13:40
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Qué se armó:** Belleza en tablet y móvil, sobre las versiones de Jess (tablet `72:29545` y móvil
`78:39182`). Se siguió el mismo método que en Bebés.

**Cómo:** los niveles se copiaron de los frames de Jess, y encima se puso el contenido de Belleza en
escritorio (`63:20192`, `63:22007` y `63:23468`). Los tres formatos dicen lo mismo.

**Rostro usa el nivel 3 de Jess (Ropa), no el último.** En el Excel tiene 9 subcategorías, igual que en
escritorio. Por eso lleva encabezado con descripción, árbol con sus subcategorías y chips.

| Belleza | Tablet | Móvil |
|---|---|---|
| 1 · Belleza e higiene | `85:27492` | `85:32643` |
| 2 · Maquillaje | `85:29310` | `85:33959` |
| 3 · Rostro | `85:31070` | `85:35251` |

**Lo propio de tablet y móvil de Jess, que ya trae Belleza:**
- **Menú lateral y filtros:** en tablet, menú lateral de 158 px con el árbol y los 6 filtros de
  escritorio. En móvil, barra de categoría y píldoras: Precio, Marca, Envío y la propia del nivel:
  - Tipo de piel en el nivel 1;
  - Tono de piel en los niveles 2 y 3.
- **Bento de «Imperdibles»:** 2 productos con su flecha.
- **Cuadrícula:** 20 productos en todos los niveles.
  - En Rostro de escritorio hay 16, así que se sumaron 4 reales del Shop: cushion Tocobo 23 Honey, base
    Luminess Airbrush, hidratante con color Laura Mercier y base airbrush Lzxlukgir.
- **Nivel 2:** con los dos carruseles de abajo:
  - «Completa tu look», con el contenido de Rostro;
  - «Volver a comprar», con el del nivel 1.
- **Árbol en tablet:** las subcategorías van en una línea con puntos suspensivos, como en Jess.
- **Banner:** el de Belleza con texto editable, escalado.
- **Chips:** en frambuesa (`#a80053`). En el nivel 3 se completaron los 8 de escritorio, porque las
  plantillas de Jess traían 6.

**Ajustes sobre las versiones de Jess, los mismos que en Bebés:**
- **Patrocinado:** pasa al 3.er lugar. En la tablet y el móvil de Jess estaba en el 4.º.
- **Menú principal en tablet:** «Tecnología» queda desactivada.
- **Flecha del bento en el nivel 2:**
  - en tablet se centró en el módulo;
  - en móvil se agregó dentro del frame, porque en el archivo de Jess está fuera.
- **Encabezados:** quedan a 40 px del contenido. Se movió el contenido donde la descripción de Belleza ocupa
  más o menos líneas que la de Moda.

**Versión anterior.** Los frames tablet y móvil anteriores de Belleza no se borraron. Están en las
secciones «Caso de uso TABLET · Belleza versión anterior (25 nov)» (`85:27491`) y «Caso de uso MOBILE ·
Belleza versión anterior (25 nov)» (`85:32642`), debajo de cada una.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - secciones `41:9916` y `41:9917`: seis frames nuevos;
  - dos secciones nuevas con los anteriores;
  - se subieron 4 fotos de producto del CDN del Shop.
- Las secciones de Jess no se modificaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió armar Belleza en tablet y móvil. Con esto, Bebés y Belleza siguen la versión definitiva de Jess
en escritorio, tablet y móvil.

**Pendiente:**
- **Correcciones de la revisión contra el Excel y el Shop:** siguen sin aplicarse en ningún formato.
- **Precios de los productos internacionales:** cambian con el tipo de cambio. En Rostro, el Shop ya muestra
  algunos distintos a los del diseño (por ejemplo, la base Neutrogena está hoy en $570.72).
