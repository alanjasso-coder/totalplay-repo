# Flujo Experiencias › Deportes › Sportium sobre las plantillas de Alan

**Fecha:** 2026-12-10 16:53
**Tipo:** Diseño
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

> **Rehecho el mismo día.** Alan borró estas copias del archivo «Experiencias» (la sección `1:6204`
> está vacía) y pidió rehacer el flujo sobre el board de Navegabilidad. Ver
> `2026-12-10_17-31_flujo-experiencias-en-navegabilidad.md`.

## Qué se hizo

Alan borró el prototipo anterior (entrada `2026-12-10_14-26`) porque no seguía lo que había
entregado. En su lugar dejó tres plantillas en la sección «Caso de uso DESK · Experiencias ›
Deportes › Sportium». El flujo se rehízo sobre ellas.

**Alcance:**
- Experiencias nivel 1 › Deportes nivel 2 › tienda Sportium.
- Termina en la tienda, porque no hay plantilla de ficha de producto (decisión de Alan).
- Solo escritorio, a 1280.

**Cómo se trabajó:**
- **Copias.** Cada plantilla se duplicó debajo de la original, y los originales no se tocaron.
- **Componentes de librería.** Ninguno se desligó ni se rehízo (pedido de Alan). Solo cambia el
  contenido: textos, propiedades y variantes.
- **Copias de componentes.** Donde faltaban piezas se copió una instancia de la propia plantilla:
  pestañas, mini cards y el carrusel de Inscripciones.
- **Datos.** Todos salen del Shop en vivo, consultado el 10 dic 2026:
  - el nivel 1 de Servicios;
  - Deportes;
  - la tienda 6412;
  - la ficha de una membresía, para el texto del hero.
- **Bloques sin datos.** Se ocultan, no se borran, según las reglas de «Casos de uso de los
  componentes DESK».
- **Imágenes.** Son marcadores grises, porque no hay material.

**Pantallas:**
- **Experiencias, nivel 1** (sobre «CLP [Moda-Nivel_1] DESK»):
  - Pestañas, árbol y mini cards con las 10 subcategorías.
  - Filtros Marca, Sucursal y Piezas, sin marcas de prueba ni Sportium.
  - 3 tarjetas de descuento con las etiquetas del sitio: 2x1 Nacho Cano, 25% OFF Kidzania y 20% OFF
    Papalote.
  - Imperdibles, «Lo más vendido» y 20 productos destacados reales.
  - Tiendas oficiales de la home.
  - Sportium no aparece en este nivel.
- **Deportes, nivel 2** (sobre «CLP [Moda-Nivel_2-MUJER] DESK»):
  - Botón de categoría «Gotchamania», la única subcategoría real.
  - Filtros Marca (2) y Sucursal (13).
  - Tiendas Sportium y Gotchamanía.
  - 20 de los 27 productos reales.
- **Tienda Sportium** (sobre «Store page [look_and_feel] DESK»):
  - Migas Inicio › Tienda › Sportium.
  - Hero con los pasos 1 y 2 de la descripción de Sportium.
  - Pestañas y mini cards con las 4 secciones de la tienda.
  - 3 tarjetas con los meses sin costo de los nombres de producto.
  - Carruseles Inscripciones 2026, Titulares 2026 y Paquetes 2026 con precios reales.

**Además:**
- Una nota debajo de cada pantalla con la fuente de cada dato y lo que se ocultó.
- Prototipo con punto de inicio en el nivel 1:
  - Deportes (pestaña, árbol o mini card) lleva al nivel 2.
  - La tarjeta Sportium lleva a la tienda.
  - «Experiencias» regresa al nivel 1.

**Ajustes a la plantilla que hay que revisar:**
- **Texto del hero de la tienda.** En la plantilla estaba detrás de la imagen; se puso al frente.
- **Pestañas de la tienda.** Van en singular («Inscripción individual 2026») para que quepan junto
  al buscador.
- **Mini cards del nivel 1.** La plantilla mostraba 4 locales y tenía 8 de librería ocultas. Se usan
  las de librería: se ven 7 y el resto entra con la flecha.
- **Alto de las tarjetas de producto locales.** Se ajusta a su contenido después de ocultar
  calificación, colores y Préstamo.

**Pendiente:**
- las imágenes;
- un componente para el filtro de precio (mínimo y máximo), que la plantilla no trae;
- «Ver todos los resultados»: hay más de 24 productos y la plantilla no lo trae;
- una plantilla de ficha de producto si el flujo debe seguir.

## Qué se modificó

- Figma «Experiencias» (`mimGqFNXth5UoEsxGKiGol`), «Page 2», sección `1:6204`:
  - tres copias nuevas: nivel 1 `14:1468`, nivel 2 `14:3457` y tienda `14:5092`;
  - tres notas;
  - el punto de inicio del prototipo.
  - Las plantillas originales (`4:12448`, `4:14437`, `4:11448`) no se tocaron.
- `changelog/2026-12-10_14-26_prototipo-experiencias-deportes-sportium.md`: nota de que esos frames
  ya no existen.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Por qué

El primer prototipo tomó la plantilla de Tecnología y armó la tienda con estructura y textos
propios. Alan pidió construir sobre lo que entregó y respetar todos los componentes de la librería,
para que la propuesta se pueda llevar a TI sin rehacerla.
