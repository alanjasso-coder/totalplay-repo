# Belleza alineada con la referencia actual de Jess, con productos reales en el nivel 1

**Fecha:** 2026-11-25 23:05
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Dónde está Belleza:** Alan pegó las páginas de categoría de Belleza en el archivo nuevo
(`WyaiH0YVrlOXPQfnQgemSO`, sección «Caso de uso DESK» `11:11453`).

**Por qué había que tocarla:** se revisaron contra las reglas de nivel de Jess, el árbol del Excel y Bebés.
Belleza seguía con la referencia del 24 nov, de antes de que Jess la actualizara. Alan aprobó aplicar todos
los cambios propuestos.

**Nivel 1 · Belleza e higiene (nuevo frame `37:9443`)**
- **Estructura:** se rehízo sobre la del nivel 1 de Bebés, que ya sigue la referencia actual:
  - menú lateral con las 13 subcategorías del Excel: Accesorios cosméticos, Cuidado bucal, Cuidado
    corporal, Cuidado del cabello, Cuidado facial, Cuidado femenino, Depilación, Electrónicos de belleza,
    Kids, Manicure y pedicure, Maquillaje, Perfumes y Rasurado;
  - columna de contenido de 908 px;
  - cuadrícula de 4 × 5.
- **Contenido que se conservó:** las pestañas, el banner, las 5 tarjetas de promoción, los 4 accesos, las
  tiendas, las marcas y los banners patrocinados de los carruseles.
- **Banner:** lleva el subtítulo «Maquillaje, cuidado y perfumes con descuentos de temporada».
- **Accesos con el nombre completo del Excel:** Manicure y pedicure, Accesorios cosméticos y Electrónicos
  de belleza.
- **Productos reales del Shop:** 39 en total, con nombre, precio, precio de lista, foto y la etiqueta
  «Internacional» donde el Shop la pone. Antes eran inventados, con imágenes generadas.
  - **Fuente:** las páginas públicas de Belleza e higiene y de sus subcategorías en totalplayshop.mx, el
    25 nov y sin sesión iniciada.
  - **Imperdibles (4):** perfume Kenzo, plancha BaBylissPRO, Glow Box de Tonymoly y kit Oya Velvet.
  - **Lo más visto:** abre con la base líquida Neutrogena, que es lo que presenta su banner «Cobertura
    ligera todo el día».
  - **Completa tu rutina:** abre con el desmaquillante Neutrogena, para el banner «Desmaquilla en un solo
    paso».
  - **Volver a comprar:** abre con el shampoo Oya Velvet, para el banner «Tu shampoo de siempre, a un
    clic».
  - **Cuadrícula de 20:** perfumes, electrónicos, skincare, maquillaje y cabello. La promo exclusiva va
    primero (Ferragamo Amo) y el patrocinado en tercer lugar (Maybelline Super Stay).
  - **Etiquetas:** el descuento y las mensualidades de los carruseles se calcularon con el precio y el
    precio de lista. El «2x1» y el «N meses de $00.00» de la cuadrícula quedan como en Bebés, por la regla
    de Jess.
- **Frame anterior:** el nivel 1 anterior (`11:11454`) no se borró. Se sacó de la sección y se renombró
  «… · versión anterior (24 nov)». Se puede borrar cuando el equipo lo apruebe.

**Nivel 2 · Maquillaje (`11:12782`)**
- **Pestañas:** ahora son Maquillaje y sus hijas (Ojos, Labios, Rostro y Corporal). Antes mostraban las
  categorías hermanas y no aparecía Maquillaje.
- **Chips:** pasan al rojo de Bebés, en lugar del magenta.

**Nivel 3 · Rostro (`11:13883`)**
- **Árbol:** lleva los dos niveles padre: ‹ Belleza e higiene › Maquillaje › Rostro.
- **Barra:** dice «Resultados para "Rostro"», en lugar de «Maquillaje para rostro».

**Menú principal:** «Tecnología» aparecía como activa en todas las páginas de categoría y se desactivó.
Aplica a los 3 niveles de Belleza y a los de Bebés en escritorio y tablet.

**Lo que se revisó y se dejó igual:**
- **Subtítulo de la quinta tienda:** «MAC · Maquillaje profesional» se mantiene. En Bebés la quinta tienda
  también lo lleva, así que es parte del diseño de Jess y no un descuido.
- **Carruseles sin descuento:** en dos tarjetas de carrusel no aparece el % de descuento, porque esa
  variante de tarjeta no lo trae. Pasa igual en Bebés.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «Page 1»:
  - frame nuevo `37:9443` (nivel 1 de Belleza);
  - `11:11454` sacado de la sección y renombrado;
  - `11:12782` y `11:13883` ajustados;
  - menú principal de `1:3349`, `1:4879`, `1:5981`, `15:4111`, `15:4679` y `15:5247`.
- Se subieron 39 fotos de producto del CDN del Shop (`salesforceprod.sistemastp.com.mx`). Los frames
  temporales de la subida ya se borraron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Bebés ya seguía la referencia actual de Jess y Belleza no, y las dos categorías son de Alan. Además, el
nivel 1 era el único con productos inventados: los niveles 2 y 3, y todo Bebés, ya usaban productos reales
del Shop.

**Pendiente:**
- **Para decidir con el equipo:**
  - el filtro «Acabado» del nivel 3, que es una propuesta nuestra porque el Shop no lo tiene;
  - si las 9 hijas de Rostro, que son nivel 4, se quedan en el árbol.
- **Tablet y móvil de Belleza:** todavía no existen.
- **Bebés, nivel 1:** los carruseles de abajo empiezan en x 53 y no en el margen de 32 px. No se tocaron.
