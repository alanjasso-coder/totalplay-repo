# Bebés en tablet rehecho sobre la versión tablet de Jess

**Fecha:** 2026-11-26 13:26
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Jess publicó su versión tablet, también con Moda como ejemplo (sección «Caso de uso TABLET Jess MODA»,
`72:29545`). Bebés en tablet se rehízo sobre ella con la lógica de Bebés.

**Cómo se armó:** los niveles se copiaron de los frames tablet de Jess, y encima se puso el contenido que ya
tiene Bebés en escritorio (`51:18513`, `51:20328` y `51:21789`). Así tablet y escritorio dicen lo mismo.

| Bebés | Diseño tablet de Jess | Frame |
|---|---|---|
| 1 · Bebés | Nivel 1 | `74:23542` |
| 2 · Comida para bebé y lactancia | Nivel 2 | `74:25360` |
| 3 · Biberones y tetinas | Nivel 4, el último (Biberones no tiene subcategorías) | `74:27120` |

**Lo propio de la tablet de Jess, que ya trae Bebés:**
- **Menú lateral:** 158 px, con el árbol y los mismos 6 filtros de escritorio.
- **Bento de «Imperdibles»:** muestra 2 productos con su flecha, y no 4 como en escritorio.
- **Cuadrícula:** 20 productos en 2 columnas en todos los niveles, también en el último.
  - En el nivel 3 de escritorio hay 16 productos, así que se sumaron 4 tetinas Dr. Brown's reales del
    Shop (cuello ancho nivel 3 y nivel 4, nivel Y para cereal y prematuro).
- **Nivel 2:** suma dos carruseles abajo, que en escritorio no lleva:
  - «Completa su alimentación», con el contenido del nivel 3;
  - «Volver a comprar», con el del nivel 1.
- **Banner:** el de Bebés con texto editable, escalado al espacio de 506 px.
- **Chips del nivel 2:** con el color de Bebés (`#007085`).

**Ajustes sobre la tablet de Jess, los mismos que en escritorio:**
- **Patrocinado:** pasa al 3.er lugar en los tres niveles. En su tablet estaba en el 4.º.
- **Menú principal:** «Tecnología» queda desactivada.
- **Flecha del bento en el nivel 2:** se centró en el módulo. En el frame de Jess quedaba pegada arriba.
- **Encabezado del nivel 2:** se dejaron 40 px hasta el contenido.
- **Árbol:**
  - se ajusta a su contenido, sin huecos;
  - las subcategorías van en una línea con puntos suspensivos, como «Conjunt…» y «Bolsos y car…» en la
    tablet de Jess;
  - antes de este ajuste, en el nivel 2 se partían a media palabra por lo angosto de la columna;
  - en el nivel 2 quedan muy recortadas (unos 8 caracteres).
- **Árbol del nivel 3:** dos niveles padre: ‹ Bebés › Comida para bebé y lactancia › Biberones y tetinas.

**Lo que no se aplicó:** las correcciones de la revisión contra el Excel y el Shop todavía esperan el visto
bueno. Por eso tablet repite lo de escritorio:
- «Zapatos» en el árbol;
- las 15 subcategorías de Comida para bebé y lactancia;
- chips «Lactancia», «Esterilizadores», «Fórmulas» y «Papillas»;
- accesos «Autoasiento», «Baño» y «Para mamá»;
- marcas y rangos de precio.

**Versión anterior.** Los frames tablet anteriores de Bebés no se borraron. Están en la sección «Caso de uso
TABLET · Bebés versión anterior (25 nov)» (`74:23541`), debajo de la de tablet.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - sección `1:13238`: tres frames tablet nuevos;
  - sección nueva `74:23541` con los anteriores;
  - se subieron 4 fotos de producto del CDN del Shop.
- La sección de Jess no se modificó.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió corregir Bebés tablet con la lógica de la versión tablet de Jess.

**Pendiente:**
- **Correcciones contra el Excel y el Shop:** aplicarlas en escritorio y tablet cuando Alan las apruebe.
- **Árbol del nivel 2:** decidir con Jess si los nombres recortados en tablet se quedan así o se reduce la
  sangría.
- **Bebés móvil y Belleza tablet y móvil:** siguen la versión anterior.
