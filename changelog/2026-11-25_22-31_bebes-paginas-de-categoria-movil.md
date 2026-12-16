# Páginas de categoría de Bebés en móvil (niveles 1–3)

**Fecha:** 2026-11-25 22:31
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armó la versión móvil de las tres páginas de categoría de Bebés. La ruta es la misma de escritorio y
tablet: Bebés → Comida para bebé y lactancia → Biberones y tetinas.

**Base:** la plantilla móvil del equipo, «CLP [look_and_feel] MOBILE» (sección «Caso de uso MOBILE»,
`1:18307`). Se duplicó una vez por nivel dentro de la misma sección, y la plantilla original no se tocó.

**De la plantilla se tomó el diagramado:**
- 440 px de ancho y una sola columna, con contenido de 392 px y márgenes de 24;
- la barra de categoría con flecha de regreso, en lugar del árbol y las pestañas;
- la barra de filtros en píldoras, fija sobre la cuadrícula, que en móvil reemplaza el menú lateral;
- la cuadrícula de 2 columnas;
- los carruseles que asoman por la derecha;
- el footer en acordeón.

**De escritorio se tomaron el contenido y las reglas por nivel.** Mismos productos, precios, fotos, banners,
tiendas y marcas que en `1:3349`, `1:4879` y `1:5981`. Escritorio y tablet no se modificaron.

| Nivel | Frame | Qué lleva |
|---|---|---|
| 1 · Bebés | `27:5985` | Barra «‹ Bebés»; **sin barra de filtros**; banner Buen Mes; 5 tarjetas de promoción; 4 accesos con descuento (% OFF); «Imperdibles del buen mes» en coral con 4 productos; Lo más visto; tiendas oficiales; marcas destacadas; cuadrícula de 20 con promo exclusiva primero y patrocinado en tercer lugar; Prepárate para su llegada; Volver a comprar |
| 2 · Comida para bebé y lactancia | `27:6402` | Barra «‹ Comida para bebé y lactancia»; 8 chips rojos; Imperdibles con 6 productos; Últimas piezas a súper precio; tiendas; marcas; **filtros generales** en píldoras (Precio y Marcas) sobre la cuadrícula de 20 |
| 3 · Biberones y tetinas | `27:6819` | Barra «‹ Biberones y tetinas»; Lo más visto; **filtros específicos** en píldoras (Precio, Marca y Capacidad) más «Ordenar por»; cuadrícula de 16; Completa su alimentación; También te puede interesar |

**Ajustes propios del formato móvil:**
- **Banner:** el de escritorio, con su texto editable, a escala 0.55 y recortado a 440 px de ancho. Los
  puntos del carrusel van a la derecha.
- **«Imperdibles»:** las tarjetas van en filas de 2, con 2 filas en el nivel 1 y 3 en el nivel 2.
- **Nivel 3:** se agregó la píldora «Ordenar por», que hace el papel de la barra «Resultados para… /
  Ordenar por» de escritorio. Queda asomando por la derecha de la barra de filtros, que se desplaza en
  horizontal.
- **Tiendas oficiales:** el subtítulo «Subtítulo de apoyo» se ocultó, igual que en tablet.
- **Etiquetas:** las de la cuadrícula se dejaron como en escritorio.
- **Bloques que no aplican a un nivel:** quedaron ocultos dentro del frame, no borrados.
- **Separación:** 40 px entre bloques. El banner va pegado a la barra de categoría, como en la plantilla.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1», sección `1:18307`: tres frames móviles nuevos
  (`27:5985`, `27:6402` y `27:6819`), copias de la plantilla `1:10419` con el contenido de Bebés.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió seguir con móvil después de tablet. El 24 nov Jessica mostró que la mayor parte del tráfico del
Shop llega desde dispositivos móviles.

**Pendiente, a revisar con el equipo:**
- **Subcategorías del nivel 1 en móvil:** el nivel 1 de móvil no muestra la lista de las 10
  subcategorías, que en escritorio y tablet va en el menú lateral. La plantilla no tiene dónde ponerla, y
  se asume que vive detrás de la barra de categoría. Los chips quedaron solo para el nivel 2, según la
  regla de Jess.
- **«Ordenar por» del nivel 3:** confirmar si va como píldora.
- **Subtítulo del banner:** a esta escala mide 8 px y toca la foto. Conviene una pieza propia para móvil.
