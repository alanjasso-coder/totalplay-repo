# Bebés en móvil rehecho sobre la versión móvil de Jess

**Fecha:** 2026-11-26 13:33
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**El encargo:** Jess publicó su versión móvil, otra vez con Moda como ejemplo (sección «Caso de uso MOBILE»,
`78:39182`). Alan pidió rehacer Bebés móvil sobre ella.

**Cómo se armó:** los niveles se copiaron de los frames móviles de Jess, y encima se puso el contenido de
Bebés que ya está en desktop y tablet. Así los tres formatos dicen lo mismo.

| Bebés | Diseño móvil de Jess | Frame |
|---|---|---|
| 1 · Bebés | Nivel 1 | `82:26338` |
| 2 · Comida para bebé y lactancia | Nivel 2 | `82:27654` |
| 3 · Biberones y tetinas | Nivel 4, el último (Biberones no tiene subcategorías) | `82:28946` |

**Lo propio del móvil de Jess, que ya trae Bebés:**
- **Barra de categoría:** con flecha de regreso y el nombre actual, en lugar del árbol.
- **Filtros:** en píldoras, encima de la cuadrícula: Precio, Marca, Envío y la propia de cada nivel:
  - Edad en el nivel 1;
  - Etapa en el nivel 2;
  - Capacidad en el nivel 3.
- **Encabezado:** título y descripción en el nivel 2. En el nivel 3 va la caja «1 a 48 de 472 resultados
  para "biberones y tetinas"».
- **Bento de «Imperdibles»:** 2 productos con su flecha.
- **Cuadrícula:** 20 productos en 2 columnas en los tres niveles. El nivel 3 lleva las mismas 4 tetinas
  extra que tablet.
- **Nivel 2:** con los dos carruseles de abajo («Completa su alimentación» y «Volver a comprar»), igual que
  en tablet.
- **Banner:** el de Bebés con texto editable, escalado a 440 px.
- **Chips del nivel 2:** con el color de Bebés (`#007085`), alineados a la izquierda y con desplazamiento
  horizontal.

**Ajustes sobre el móvil de Jess:**
- **Patrocinado:** pasa al 3.er lugar en los tres niveles. En su móvil estaba en el 4.º.
- **Flecha del bento en el nivel 2:**
  - en el archivo de Jess estaba fuera del frame (`78:42671`, suelta en la sección);
  - se agregó dentro del nivel 2, en la misma posición relativa que en su nivel 1.
- **Encabezado del nivel 2:** la descripción de Bebés ocupa una línea más, así que el contenido bajó 12 px
  para dejar 40 px, como en Moda.

**Lo que no se aplicó:** las correcciones de la revisión contra el Excel y el Shop siguen esperando el visto
bueno. Por eso móvil repite:
- los chips «Lactancia» y «Esterilizadores»;
- los accesos «Autoasiento», «Baño» y «Para mamá».

**Versión anterior.** Los frames móviles anteriores de Bebés no se borraron. Están en la sección «Caso de uso
MOBILE · Bebés versión anterior (25 nov)» (`82:26337`), debajo de la de móvil.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - sección `1:18307`: tres frames móviles nuevos;
  - sección nueva `82:26337` con los anteriores.
- La sección de Jess no se modificó.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió crear o mejorar Bebés móvil con base en la versión móvil de Jess. Con esto Bebés ya sigue la
versión definitiva en desktop, tablet y móvil.

**Pendiente:**
- **Correcciones contra el Excel y el Shop:** aplicarlas en los tres formatos cuando Alan las apruebe.
- **Belleza tablet y móvil:** siguen la versión anterior.
