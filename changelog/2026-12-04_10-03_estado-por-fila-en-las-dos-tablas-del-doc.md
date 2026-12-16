# Estado por fila en las dos tablas del doc «Inconsistencias · CLP»

**Fecha:** 2026-12-04 10:03
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

En la página hay dos copias de la tabla del bloque 2 del doc, y cada una corresponde a boards distintos:
- **Tabla 1** (`853:26998` y `853:27001`), junto a nuestros CLP: el de las medidas del manual y el de las medidas PD.
- **Tabla 2** (`869:27172` y `869:27173`), junto a las secciones de referencia. Al parecer, esas secciones son de Ana Ceci.

La tabla 2 tenía una copia de los checks de la tabla 1, que no decían la verdad de sus boards. Alan pidió que cada tabla
muestre qué se corrigió, qué no y por qué, en pocas palabras y con su check.

**Cambios en las dos tablas:**
- **Las 8 filas tienen estado y motivo.** Cada fila lleva su check con el estado y debajo una línea corta con el motivo,
  en gris. Esto incluye la fila de la tabla chica de Moda en mobile.
- **Cuatro estados, cada uno con su color:**

  | Estado | Color | Ícono |
  |---|---|---|
  | Corregido | verde | palomita |
  | Ya cumplía | azul | palomita |
  | Parcial | ámbar | palomita |
  | No aplica | gris | guion |

- **Título arriba de cada tabla**, en blanco sobre el lienzo, que dice a qué boards se refiere.

**Tabla 1 · nuestros CLP:**

| Fila | Estado | Motivo |
|---|---|---|
| Encabezado propio en el nivel 1 | Corregido | Se agregó «Tecnología» dentro del banner. |
| Botones de distintos anchos | Corregido | PD a 215 px con «…». En el manual ya medían 245. |
| «Limpiar filtros», rango y opiniones | Ya cumplía | Nuestros paneles no los tenían. |
| Control de opción única | Corregido | Precio pasó a círculo. El nivel 4 suma Conectividad: 8 filtros. |
| Moda: listado en 4 columnas | Corregido · manual | Manual en 5 columnas. PD sigue en 4 por su columna de 908. |
| Moda: tamaños de pantalla, barra secundaria y filtros en mobile | No aplica | Moda está en la página 01-Moda. |

El check de «Limpiar filtros» volvió a «Ya cumplía». El 3 de diciembre se había cambiado a «Corregido», pero esa
corrección se hizo en las referencias y no en nuestros CLP.

**Tabla 2 · secciones de referencia:**

| Fila | Estado | Motivo |
|---|---|---|
| Encabezado propio en el nivel 1 | Corregido | Se ocultó «Televisión y Video». El banner ya dice «en Tecnología». |
| Botones de distintos anchos | Corregido | 245 px en desktop y tablet; 211 en los chips de mobile. |
| «Limpiar filtros», rango y opiniones | Corregido | Ocultos en los 13 paneles. |
| Control de opción única | Parcial | Ya usan casillas. Faltan los 8 filtros: hay que decidir cuáles. |
| Moda: listado en 4 columnas | Ya cumplía | Su listado ya va en 5 columnas. |
| Moda: tamaños de pantalla, barra secundaria y filtros en mobile | No aplica | Moda está en la página 01-Moda. |

La página de Moda se confirmó leyendo el nodo `9:4934` del doc: es «CLP [Moda-Nivel_2-MUJER] DESK», en la página «01-Moda».

**Revisión con capturas.** Se armó una vista previa temporal de cada tabla con sus checks y se borró al terminar. Las
etiquetas «Estado» que se habían puesto en el encabezado se quitaron, porque se encimaban con «Ver en Figma».

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA` («Navegabilidad»), página «🖍️ UI caos de uso»:
  - **Grupo de la tabla 1:** `855:13417`, ahora «estado · nuestros CLP (medidas del manual y medidas PD)».
  - **Grupo de la tabla 2:** `869:27174`, ahora «estado · secciones de referencia (sí hay título, no hay título, tablet y
    mobile)».
  - **Por grupo:** 3 checks nuevos para las filas de Moda, 8 textos de motivo y el título.

## Por qué

Para que cada tabla diga la verdad de los boards que tiene al lado. Así se lee de un vistazo qué ya está, qué falta y por
qué.

**Pendiente:** decidir los 8 filtros de las secciones de referencia, para pasar esa fila de Parcial a Corregido.
