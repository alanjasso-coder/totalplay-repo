# Páginas de categoría de Belleza en tablet y móvil (niveles 1–3)

**Fecha:** 2026-11-25 23:14
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armaron las versiones tablet y móvil de las tres páginas de categoría de Belleza. Siguen la ruta de
escritorio: Belleza e higiene → Maquillaje → Rostro.

**Base.** Las plantillas tablet y móvil del equipo (`1:9851` y `1:10419`) ya no están en el archivo: sus
secciones solo tienen las páginas de Bebés. Por eso cada nivel parte de su equivalente en Bebés, que salió de
esas plantillas y ya tiene la estructura de cada nivel:
- el diagramado de 744 / 440 px;
- los bloques que se muestran y los que se ocultan;
- los filtros en el menú lateral o en píldoras;
- la barra «Resultados para…» del nivel 3.

**El contenido es el de Belleza en escritorio** (`37:9443`, `11:12782` y `11:13883`). Escritorio no se
modificó.

| Nivel | Tablet | Móvil | Qué lleva |
|---|---|---|---|
| 1 · Belleza e higiene | `41:9918` | `41:11663` | Menú lateral con las 13 subcategorías (en tablet), banner con subtítulo, 5 promociones, 4 accesos, «Imperdibles» con 4 productos reales, Lo más visto, tiendas, marcas, cuadrícula de 20, Completa tu rutina y Volver a comprar |
| 2 · Maquillaje | `41:10518` | `41:12112` | Pestañas Maquillaje, Ojos, Labios, Rostro y Corporal (en tablet); filtros Precio y Marcas; 4 chips rojos; Imperdibles con 6 productos; Últimas piezas; tiendas; marcas; cuadrícula de 20 |
| 3 · Rostro | `41:11094` | `41:12537` | «Resultados para "Rostro"» (en tablet); árbol ‹ Belleza e higiene › Maquillaje › Rostro con sus 9 hijas; filtros Precio, Marca y Acabado (en móvil, píldoras más «Ordenar por»); Lo más visto; cuadrícula de 16; Completa tu look; También te puede interesar |

**Las etiquetas siguen a escritorio:** el precio de lista y «Internacional» se encienden tarjeta por
tarjeta, con las propiedades del componente, donde escritorio los muestra.

**Dónde están:** en dos secciones nuevas debajo de la de escritorio, «Caso de uso TABLET · Belleza»
(`41:9916`) y «Caso de uso MOBILE · Belleza» (`41:9917`). Siguen la misma disposición que las de Bebés.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»: dos secciones nuevas con tres frames cada una.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió armar tablet y móvil de Belleza después de alinear escritorio con la referencia actual de Jess.
Con esto, Belleza y Bebés quedan con los tres formatos.

**Pendiente:**
- **Para revisar con el equipo:** los mismos puntos que en Bebés móvil:
  - en el nivel 1, la lista de subcategorías no tiene lugar en móvil;
  - «Ordenar por» va como píldora;
  - el subtítulo del banner queda muy chico en móvil.
- **Para decidir:** el filtro «Acabado» y las hijas de Rostro (nivel 4) en el árbol.
- **Plantillas tablet y móvil:** confirmar si se borraron a propósito.
