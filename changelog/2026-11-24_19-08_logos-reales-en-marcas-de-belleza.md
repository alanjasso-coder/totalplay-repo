# Logos reales en «Marcas destacadas» de Belleza (niveles 1 y 2)

**Fecha:** 2026-11-24 19:08
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

> **Superada (20:01 del mismo día):** estos logos se sustituyeron por las marcas e imágenes del módulo
> «Marcas Destacadas» del Shop real. Ver `2026-11-24_20-01_belleza-con-productos-y-marcas-reales-del-shop.md`.

## Qué se hizo

En la página de categoría de Belleza, nivel 1, la sección «Marcas destacadas» tenía los nombres de las
marcas escritos como texto. Se cambiaron por los logos reales, a pedido de Alan.
- **Cómo van:** como vectores editables, centrados en cada tarjeta, con sus colores de marca.
- **Dónde están:** Figma «Navegabilidad», frame `86:3`, bloque `86:989`.

| Marca | Capa | Fuente |
|---|---|---|
| L'Oréal Paris | `logo/loreal-paris` | Sitio oficial, `loreal-paris.com.mx/frontend/static/icons/loreal-paris-logo.svg`. Viene en blanco para el header oscuro de la marca; se pasó a negro para la tarjeta blanca |
| Maybelline New York | `logo/maybelline-new-york` | Wikimedia Commons, «Maybelline-Logo.svg» (dominio público) |
| Nivea | `logo/nivea` | Wikimedia Commons, «NIVEA logo 2021.svg» (dominio público), el círculo azul vigente |
| Garnier | `logo/garnier` | Wikimedia Commons, «Garnier wordmark.svg» (dominio público) |
| Neutrogena | `logo/neutrogena` | Wikimedia Commons, «Neutrogena logo.svg» (dominio público) |
| Pantene | `logo/pantene` | Wikimedia Commons, «Pantene.svg» (dominio público) |
| Revlon | `logo/revlon` | Wikimedia Commons, «Revlon logo.svg» (dominio público) |

Antes de subirlos se revisó que los SVG no tuvieran scripts ni referencias externas. Para la versión que
vaya a TI conviene pedir los archivos oficiales a cada marca o a marketing.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA`, frame `86:3`:
  - siete logos vectoriales nuevos;
  - se borraron los textos de marca creados antes;
  - se ocultó el texto «REVLON» de la última tarjeta.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Con nombres en texto la sección parecía un marcador de posición. La referencia de Moda usa logos reales
(Nike, Adidas, Levi's), y la sección tenía que verse igual para la presentación del 25 nov.

## Ampliación: nivel 2 (Maquillaje), 19:20

A pedido de Alan, «Marcas destacadas» del nivel 2 (frame `86:1485`, bloque `86:2558`) también lleva logos
reales.
- **Copiados del nivel 1:** Maybelline New York, L'Oréal Paris y Revlon.
- **Nuevos:**

| Marca | Capa | Fuente |
|---|---|---|
| NYX Professional Makeup | `logo/nyx-professional-makeup` | Sitio oficial, `nyxcosmetics.com`: la imagen PNG del logo que va incrustada en el header. Venía en blanco y se pasó a negro. Es raster, de 505 × 144 px. El archivo `logo.png` del mismo sitio resultó ser de otra marca («NGLORA») y se descartó |
| Max Factor | `logo/max-factor` | Wikimedia Commons, «MaxFactor logo.svg» (CC BY-SA 4.0). Las letras venían en blanco sobre fondo negro y se pasaron a negro. Se quitó el eslogan «The make-up of make-up artists», que a ese tamaño era ilegible |
| Rimmel London | `logo/rimmel-london` | Wikimedia Commons, «Rimmel logo.svg» (dominio público) |
| Covergirl | `logo/covergirl` | Wikimedia Commons, «COVERGIRL logo 2017.svg» (dominio público) |

- **Lo que se quitó:** los textos de marca del nivel 2. El texto «COVERGIRL» de la última tarjeta solo
  quedó oculto.
- **Lo que no se ve en el diseño:** Rimmel y Covergirl quedan fuera del área visible del carrusel, igual
  que en la referencia.
- **Cómo se comprobaron:** con una copia temporal, que se borró después.
