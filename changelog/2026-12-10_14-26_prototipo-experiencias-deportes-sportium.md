# Prototipo Experiencias › Deportes › Sportium

> **Actualización (10 dic, 16:53):** Alan borró estos frames porque no seguían lo que había
> entregado. El flujo se rehízo sobre sus plantillas: ver
> `2026-12-10_16-53_flujo-experiencias-sobre-plantillas.md`.

**Fecha:** 2026-12-10 14:26
**Tipo:** Diseño
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armó en Figma el flujo con el que un usuario llega desde el árbol de categorías hasta una
membresía de Sportium, dentro de la sección «Caso de uso DESK · Experiencias › Deportes ›
Sportium».

Se armó en el archivo «Navegabilidad», página `08-Experiencias-Sportium`. Alan la movió después a su
propio archivo: «Experiencias» (`mimGqFNXth5UoEsxGKiGol`), página «Page 2». Las 23 conexiones del
prototipo y el punto de inicio siguen funcionando en el archivo nuevo.

**Alcance acordado:**
- Experiencias nivel 1 › Deportes nivel 2 › tienda Sportium › ficha de membresía.
- Termina en el botón de compra, sin checkout.
- Solo escritorio, a 1280.
- «Servicios» pasa a llamarse «Experiencias», como se propuso en el taller del 2 dic.

**Pantallas:**
- **Experiencias, nivel 1.** Parte de la plantilla de nivel 1 de Tecnología.
  - Sportium no aparece en el nivel 1: solo se lee en su tienda (decisión de Alan, 10 dic). El hero
    usa el título del bloque de la home «Experiencias que debes vivir», sin promoción de ningún
    seller.
  - Mini cards de las 10 categorías de nivel 2 que hay hoy.
  - Productos y tiendas reales del Shop.
  - Facetas Marca y Sucursal con valores reales.
- **Deportes, nivel 2.**
  - Nivel 3 propuesto: Gimnasios y clubes, y Gotcha y láser.
  - Tiendas Sportium y Gotchamanía.
  - Las 18 variantes de Sportium se agrupan en 3 membresías con precio «desde» y la inscripción
    visible.
  - Facetas Marca, Sucursal y Plan.
- **Tienda Sportium.**
  - Cómo funciona, con la inscripción dicha desde el principio.
  - Una tarjeta por plan.
  - Qué incluye.
  - Clubes por estado.
- **Ficha de membresía.**
  - Una sola ficha con variantes: para quién, gama y club.
  - Desglose de lo que se paga hoy: plan, inscripción y proporcional.
  - Qué pasa después de pagar, condiciones de la promoción, sobre Sportium y otros planes.

**Además:**
- Un diagrama del árbol propuesto.
- Una nota debajo de cada pantalla con las reglas aplicadas y lo que queda por confirmar.
- Dos componentes locales:
  - `card-plan-sportium`;
  - `chip-opcion`, con los estados seleccionado y normal.
- Las conexiones del prototipo, con punto de inicio en el nivel 1.

**Cómo se resolvieron los datos que faltan.** Se usaron las reglas de «Casos de uso de los
componentes DESK» (nodo `545:21185`):
- Un bloque sin datos de catálogo se omite.
- Con un solo banner, el hero va sin indicadores. Las tarjetas de descuento se omiten porque no hay
  promociones de categoría.
- Con menos de 24 productos, no lleva «Ver todos los resultados».
- Las facetas muestran 8 opciones + «Ver más».

Las imágenes son marcadores grises, porque la captura del sitio en vivo no estaba disponible. Las
marcas y productos de prueba no se muestran. El Préstamo Totalplay está oculto porque el usuario no
está identificado ([M-06]).

**Por confirmar con Sportium y TI:**
- precio por club y qué gamas hay en cada club;
- reglas de agregado y de mayor de 65;
- tiempo de contacto y cálculo del proporcional;
- cómo se valida que el comprador es suscriptor;
- si «Agregar al carrito» aplica a un servicio;
- los atributos de catálogo para Plan, titular o agregado, y gama;
- el choque de nombre entre «Experiencias» y «Experiencias y Aventuras».

**Incidencia vista en vivo:** el filtro Sucursal «Santa Fe» devuelve las 9 actividades de
Gotchamanía de Ajusco.

## Qué se modificó

- Figma «Experiencias» (`mimGqFNXth5UoEsxGKiGol`), página «Page 2». Antes, Figma «Navegabilidad»,
  página `08-Experiencias-Sportium`, que ahora está vacía. No se tocó ninguna otra página.
- `docs/roadmap.md`: «Servicios y salud» pasa a «Servicios → Experiencias» y suma el prototipo.
- `CLAUDE.md`: estado actual con el prototipo de Experiencias.

## Por qué

El dueño de servicios pidió empezar por Sportium. El problema que contó en el taller del 2 dic es que
la gente paga el plan sin saber que también se cobra la inscripción, y se molesta cuando Sportium la
contacta.

El prototipo prueba la lógica del árbol con los datos reales del Shop. También pone a la vista lo que
pidió el taller:
- separar inspiración, exploración y comparación;
- dar identidad al proveedor;
- una ficha flexible con variantes;
- explicar cómo se usa la membresía antes de pagar.
