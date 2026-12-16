# Belleza con productos, marcas e imágenes reales del Shop

**Fecha:** 2026-11-24 20:01
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se corrigieron las páginas de categoría de Belleza (Figma «Navegabilidad», sección `86:2`) con lo que
salió de la sesión del 24 nov (`transcripciones web/Contenido visual y acceso centralizado Transcript 24:nov:26.txt`).
Alan pidió basarse en lo que existe en totalplayshop.mx.

**Fuente.** Se recorrieron las páginas públicas del Shop el 24 nov, sin sesión iniciada:
- Belleza e Higiene (`/categoria/SF_totalplaymall-belleza_e_higiene`);
- Maquillaje (`…-maquillaje`);
- Rostro (`…-maquillaje-rostro`);
- Ojos (`…-maquillaje-ojos`).

Se tomaron los nombres, precios, precios de lista, filtros y fotos de producto. Las fotos salen del CDN
del propio Shop (`salesforceprod.sistemastp.com.mx`).

**Nivel 3 · Maquillaje › Rostro (`86:2683`)**
- **Productos destacados:** 16 productos reales, con sus precios. Entre ellos, Tocobo y Tir Tir
  cushion, Neutrogena, L'Oréal Paris, Kiko Milano, Merit, Covergirl, Refy, Merle Norman, Patrick Ta,
  Pink Up, Adara y Bissú.
- **Carruseles:** Lo más visto, Completa tu look y También te puede interesar. Llevan productos reales,
  y el descuento y las mensualidades se calcularon con el precio y el precio de lista del Shop.
- **Filtros, como en el Shop:**
  - Marca: Kiko Milano 156, Tarte 132, Sheglam 131, Maybelline 120 y e.l.f. 115;
  - precio en sus rangos: $0–$499 … $3,000–$3,999.
- **Acabado:** el filtro se queda como propuesta de diseño. El Shop no lo tiene.

**Nivel 2 · Maquillaje (`86:1485`)**
- **Productos:** 20 productos reales en la cuadrícula. Se sumaron tres de Ojos (KVD, MAC Paint Pot y
  Gollee Lash Lift).
- **Imperdibles:** 6 productos reales.
- **Últimas piezas:** 5 productos reales.
- **Filtros:** la marca empieza por las cinco con más productos del Shop (Inkartlink, Sheglam,
  Maybelline, Kiko Milano y e.l.f.), y el precio va en los rangos del Shop.
- **Tiendas oficiales:** MAC, Maybelline, L'Oréal Paris, Kiko Milano y NYX Professional Makeup, con las
  fotos de tienda del nivel 1.

**Marcas destacadas (niveles 1 y 2)**
- **De dónde salen:** son las del módulo «Marcas Destacadas» de la página real de Belleza, con sus
  imágenes de marca (`Sites-TP-SHOP-Library/…/Marcas destacadas/`).
- **Nivel 1:** Maybelline, MAC, BaByliss Pro, Medicube, Tocobo, Tonymoly y L'Oréal, en el orden del
  Shop.
- **Nivel 2:** Maybelline, MAC, Kiko Milano, Sheglam, e.l.f., NYX y L'Oréal.
- **Lo que se quitó:** los logos vectoriales de la entrada anterior, porque Nivea, Garnier, Neutrogena,
  Pantene, Revlon, Max Factor, Rimmel y Covergirl no están en ese módulo.

**Tiendas oficiales del nivel 1:** Nivea, Garnier y Revlon pasaron a Medicube, Tocobo y MAC, que sí están
en el Shop.

**Banners patrocinados:** cada banner presenta ahora el producto que tiene a la derecha, como pidió Beto.
Llevan 7 imágenes nuevas generadas con la IA de Figma.

| Nivel | Carrusel | Banner | Producto de al lado |
|---|---|---|---|
| 1 | Lo más visto | «Cobertura ligera todo el día» | Base líquida |
| 1 | Completa tu rutina | «Desmaquilla en un solo paso» | Agua micelar |
| 1 | Volver a comprar | «Tu shampoo de siempre, a un clic» | Shampoo |
| 2 | Últimas piezas | «Labios irresistibles con Rinna Beauty» | Kit de labios Rinna Beauty |
| 3 | Lo más visto | «Piel jugosa con Tocobo» | Tocobo cushion |
| 3 | Completa tu look | «Delineado preciso con NYX» | Delineador NYX |
| 3 | También te puede interesar | «Glow natural con Refy» | Suero iluminador Refy |

**Etiquetas:**
- «Internacional» se ocultó en los productos que en el Shop no lo son: Tocobo, Tir Tir, Gollee, las
  pestañas, Bissú, Pink Up, Adara, el pack de rubores y el potenciador de L'Oréal.
- Los estilos de etiquetas, promos y degradados no se tocaron.

**Imágenes:**
- Se subieron 44 imágenes del Shop (33 de producto y 11 de marca) y 7 generadas.
- Todas se pasaron a sus nodos, y se borraron los frames temporales de la página de Belleza y de la
  portada.
- Una generación falló y se repitió, así que fueron 8 llamadas con créditos de IA.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA`, página «05-Belleza e higiene»:
  - frame `86:3`: marcas, tiendas oficiales y banners;
  - frame `86:1485`: productos, filtros, tiendas, marcas e imágenes;
  - frame `86:2683`: productos, filtros, carruseles e imágenes.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

En la sesión del 24 nov:
- Beto contó que Hogar ya tiene imágenes en los tres niveles, y que el banner presenta al producto
  patrocinado de su derecha;
- Jessica explicó que el nivel 3 se arma con el catálogo real del Shop.

Belleza era la única con los niveles 2 y 3 en gris y con banners genéricos. Alan pidió basarse en lo que
existe en totalplayshop.mx.

**Pendiente:**
- la versión móvil y tablet;
- decidir con el equipo si el filtro «Acabado» se propone a TI;
- los productos del nivel 1, que siguen siendo ficticios, como en Moda y Hogar.
