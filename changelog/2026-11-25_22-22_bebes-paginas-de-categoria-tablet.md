# Páginas de categoría de Bebés en tablet (niveles 1–3)

**Fecha:** 2026-11-25 22:22
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armó la versión tablet de las tres páginas de categoría de Bebés. La ruta es la misma de escritorio:
Bebés → Comida para bebé y lactancia → Biberones y tetinas.

**Base:** la plantilla tablet del equipo, «CLP [look_and_feel] TABLET» (sección «Caso de uso TABLET»,
`1:13238`). Se duplicó una vez por nivel y la plantilla original no se tocó.

**De la plantilla se tomó el diagramado:**
- 744 px de ancho, con el menú lateral de 157 px y la columna de contenido de 504 px;
- la cuadrícula de 2 columnas;
- los carruseles que asoman por la derecha;
- el footer en acordeón;
- el título de la categoría (H1) arriba del contenido.

**De escritorio se tomaron el contenido y las reglas por nivel.** Mismos productos, precios, fotos, banners,
tiendas y marcas que en `1:3349`, `1:4879` y `1:5981`. Escritorio no se modificó.

| Nivel | Frame | Qué lleva |
|---|---|---|
| 1 · Bebés | `15:4111` | Pestañas de subcategorías; menú lateral con las 10 subcategorías y **sin filtros**; banner Buen Mes; 5 tarjetas de promoción; 4 accesos con descuento (% OFF); «Imperdibles del buen mes» en coral con 4 productos; Lo más visto; tiendas oficiales; marcas destacadas; cuadrícula de 20 con promo exclusiva primero y patrocinado en tercer lugar; Prepárate para su llegada; Volver a comprar |
| 2 · Comida para bebé y lactancia | `15:4679` | Pestañas con la subcategoría y sus hijas; **filtros generales** (Precio en los rangos del Shop y Marcas); 8 chips rojos; Imperdibles con 6 productos; Últimas piezas a súper precio; tiendas; marcas; cuadrícula de 20 |
| 3 · Biberones y tetinas | `15:5247` | La barra «Resultados para…» con «Ordenar por» en lugar de las pestañas; árbol con dos niveles padre; **filtros específicos**: Precio, Marca (Dr. Brown's 78, Evenflo 42, Avent 36, Pigeon 31, Nuby 25) y Capacidad (2–11 oz); Lo más visto; cuadrícula de 16; Completa su alimentación; También te puede interesar |

**Ajustes propios del formato tablet:**
- En «Imperdibles» las tarjetas van en filas de 2: el nivel 1 tiene 2 filas y el nivel 2 tiene 3.
- Los bloques que no aplican a un nivel quedaron ocultos dentro del frame, no borrados. Por ejemplo,
  banner, promos y accesos en los niveles 2 y 3, o tiendas y marcas en el nivel 3.
- **Pestañas:** ninguna va activa, igual que en escritorio. La plantilla traía una activa con el color
  del texto sobrescrito.
- **Tiendas oficiales:** el subtítulo «Subtítulo de apoyo» se ocultó, porque en escritorio no lo llevan.
- **Etiquetas:** se dejaron tal como están en escritorio, siguiendo la regla de Jess de no cambiarlas.
  Son el «2x1» y el «N meses de $00.00» de la cuadrícula.
- Los bloques se reacomodaron de arriba abajo con 40 px entre ellos, y el footer queda debajo del bloque
  más largo, sea el contenido o el menú lateral.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»: tres frames tablet nuevos (`15:4111`, `15:4679` y
  `15:5247`), copias de la plantilla `1:9851` con el contenido de Bebés.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió la versión tablet de Bebés con la diagramación de la plantilla del equipo, y que respetara todo
lo decidido en escritorio. El 24 nov Jessica mostró que la mayor parte del tráfico del Shop llega desde
dispositivos móviles, así que los formatos chicos son lo siguiente después de escritorio.

**Pendiente:**
- ~~la versión móvil~~: se armó a continuación, ver `2026-11-25_22-31_bebes-paginas-de-categoria-movil.md`;
- confirmar con el equipo si el nivel 3 lleva a la vez el H1 y la barra «Resultados para…», que dicen lo
  mismo. Se dejaron los dos para respetar la plantilla y escritorio.
