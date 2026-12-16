# Tienda de Sportium: bloque «Más planes para elegir» (tarjeta grande + cuadrícula)

**Fecha:** 2026-12-11 11:06
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan mostró el bloque «tarjeta grande + cuadrícula» de la plantilla (el de «Gafas inteligentes») y
pidió implementarlo. Ese bloque ya estaba en la tienda, oculto (`1203:15188`). Se activó
(Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, tienda `1203:14805`):

- **Lugar:** después de «Paquetes 2026» y antes de «Un Sportium cerca de ti», que es donde lo trae la
  plantilla. Lleva el título «Más planes para elegir» (copia de los demás títulos de sección).
- **5 productos reales del Shop:**
  - Tarjeta grande: Agregado Mayor 65 Años Anualidad En Sportium Desierto Y Premium Plus ($15,695),
    que se movió desde «Paquetes 2026». Allí la tarjeta queda oculta, no borrada.
  - Cuadrícula: Titular Mayor 65 Años Desierto Y Premium Plus ($15,695), Titular Mayor 65 Años Gama
    «a» ($14,245), Agregado Fin De Semana Gama «b» ($8,495) y Agregado Mayor 65 Años Gama «a»
    ($14,245). Eran los 4 productos de la tienda que no aparecían en ningún carrusel.
- **Imágenes:** la que cada producto ya tiene en el nivel 2, así que no hay fotos repetidas ni
  créditos de IA.
- **Texto:** nombre del Shop a 2 líneas (se recorta con «…» como en las tarjetas de los carruseles) y
  precio. Se ocultó la fila de «2x1» y precio anterior: Sportium no tiene descuentos.
- La tienda pasó de 4226 a 5062 px de alto; el bloque de clubes y el footer bajaron. Las notas de la
  tienda, tu plantilla y el frame exterior se movieron debajo.

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805` (bloque `1203:15188`, título nuevo, tarjeta `1203:15723`
  oculta, clubes `1203:15169` y `1310:23`, footer `1203:14894`) y notas `1205:15413`.
- `docs/roadmap.md`: estado del prototipo.

## Notas

- **No son tarjetas de librería.** El bloque de la plantilla usa marcos «card-category» con imagen,
  nombre y precio; por eso no llevan el botón «+». Es como viene en el layout.
- **Los precios y nombres** salen de la tienda real (11 dic). Los nombres no llevan el club que el
  Shop agrega al final de cada tarjeta.
- **Verificación:** captura del bloque y de la tienda completa. Inventario de imágenes de la tienda:
  45 distintas, ninguna repetida; comparte con el nivel 2 solo las 18 de los productos y nada con el
  nivel 1. Nada commiteado.

## Por qué

Alan pidió respetar el layout de la plantilla. Este bloque es parte de ella y le da a la tienda un
ritmo distinto al de los carruseles; usar los productos que faltaban evita repetir contenido.
