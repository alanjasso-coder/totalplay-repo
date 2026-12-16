# Portal web Marketplace · el trabajo de diseño

**Foco del equipo desde el 2026-10-13:** el portal Marketplace de Totalplay (Totalplay Shop,
`totalplayshop.mx`), ya publicado. Sistemas (TI) lo construyó con IA; el equipo de diseño audita lo que
bloquea la compra y entrega propuestas concretas para que TI las implemente. El contexto, las prioridades y quién decide
están en [`../docs/roadmap.md`](../docs/roadmap.md).

Esta carpeta guarda **lo que se hace**: fichas, wireframes, capturas, análisis y entregables. Está dividida por
**etapa del recorrido de compra**, en el orden en que una persona usa la tienda. La lógica completa del orden del repo
está en [`../docs/estructura-del-repo.md`](../docs/estructura-del-repo.md).

## Las etapas y dónde vive cada una

| Carpeta | Etapa | Qué hay | Dónde mirar el estado |
|---|---|---|---|
| [`10-catalogo-y-categorias/`](./10-catalogo-y-categorias/README.md) | Descubrir | Páginas de categoría (CLP), PLP, árbol de categorías, imágenes del Shop para Page Designer, manual de medidas y revisión de preprod | `roadmap.md` → «Páginas de categoría (CLP)» y «PLP» |
| *(20, reservado)* | Ficha de producto y tiendas | Hoy sin entregables en el repo | — |
| [`30-acceso-y-cuenta/`](./30-acceso-y-cuenta/README.md) | Entrar | Login y registro: dudas abiertas, auditoría y discovery, wireframes de registro, código, contraseña y dirección | `roadmap.md` → «Login y registro» |
| [`40-checkout-y-pago/`](./40-checkout-y-pago/README.md) | Pagar | Fichas de checkout, wireframes, capturas de la demo de plazos fijos; el discovery de crédito está en `30-…/` | `roadmap.md` → «Préstamo Totalplay» |
| [`50-footer-y-ayuda/`](./50-footer-y-ayuda/README.md) | Después de comprar y ayuda | Footer y las páginas de Métodos de pago, Preguntas frecuentes y Facturación; hallazgos F-NN | su README y `roadmap.md` → «Footer» |
| [`60-sellers/`](./60-sellers/README.md) | El otro lado del marketplace | Registro y onboarding de sellers: flujo de afiliación, correos, inventario del portal de Dev | [`../docs/sellers.md`](../docs/sellers.md) |
| [`70-experiencias-y-salud/`](./70-experiencias-y-salud/README.md) | Categorías nuevas | Experiencias (antes Servicios; prototipo Sportium) y el taller de servicios de salud | `roadmap.md` → «Servicios y salud» |

Los números van de 10 en 10 para poder intercalar una etapa nueva (la 20 está reservada para la ficha de producto y
las tiendas) sin renombrar las demás.

## Cómo seguir lo que hace Alan

Los frentes de Alan al 9 dic, según [`../docs/roadmap.md`](../docs/roadmap.md) (esa sección es la fuente; aquí solo se
dice dónde está cada uno):

| Frente | Carpeta |
|---|---|
| Responsivos de la PLP | `10-catalogo-y-categorias/` |
| Páginas de categoría: los 8 filtros de las secciones de referencia y el Excel del árbol para Nallely | `10-catalogo-y-categorias/` |
| Login y registro: auditoría y datos de Diego | `30-acceso-y-cuenta/` |
| Discovery de crédito (Préstamo Totalplay y plazos fijos) | `30-acceso-y-cuenta/` y `40-checkout-y-pago/` |
| Salud: mapa de actores (borrador) | `70-experiencias-y-salud/` |
| Experiencias › Deportes › Sportium (prototipo de escritorio) | `70-experiencias-y-salud/` |
| Registro de sellers (paso 3, Documentos) y landing | `60-sellers/` |
| Páginas del footer (Métodos de pago, Preguntas frecuentes, Facturación) | `50-footer-y-ayuda/` |

Para lo más reciente, mira `../changelog/` (ordenado por fecha) y las últimas filas de
[`../fuentes/transcripciones/_indice.md`](../fuentes/transcripciones/_indice.md).

## Cómo se entrega a Sistemas

Según `roadmap.md` («Cambios desde el 2026-11-24»): la entrega va por **Jira y Figma**, no por fichas de Notion. Las
páginas de categoría se entregan como un ticket dividido en 16 componentes, con un Google Doc que enlaza a Figma, y lo sube
Odilia. Una incidencia es un ticket con captura y la corrección esperada. Las reglas de cada componente van en Figma.

## Dónde está el diseño (Figma)

El diseño vive en Figma; el repo guarda las notas, las fichas y las evidencias. Los archivos que citan los documentos:

| Archivo | Para qué | Citado en |
|---|---|---|
| «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`) | Páginas de categoría, uno por categoría, y el prototipo de Sportium | `docs/roadmap.md` |
| «marketplace-UX-UI-refinement» (`C3CXTEKITTvZQWXsqnwSg9`) | Propuesta web de login y registro, escritorio y móvil | `30-acceso-y-cuenta/dudas-abiertas-login-registro.md` |
| «Portal de sellers» (`0shmpyzTaVEg0duAzKitIF`) | Paso 3 del registro de sellers en alta fidelidad | `docs/sellers.md` |
| «Marketplace páginas del footer» | Métodos de pago, Preguntas frecuentes y Facturación | `50-footer-y-ayuda/README.md` |
| FigJam «Scratchpad del sprint» (`xdXZPedLkF2EelrSyUwPVK`) | Mapa de actores de salud | `docs/roadmap.md` |

## Convenciones de esta carpeta

- Una carpeta nueva por etapa solo cuando hay un entregable que meter (no se crean vacías).
- Las imágenes de referencia de una pantalla van en `wireframes/`; las capturas de evidencia, en `capturas-…/`.
- Las transcripciones no se copian aquí: se enlaza a [`../fuentes/transcripciones/`](../fuentes/transcripciones/_indice.md).
