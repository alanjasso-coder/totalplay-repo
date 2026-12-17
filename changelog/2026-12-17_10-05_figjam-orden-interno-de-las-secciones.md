# Orden interior del FigJam: stickies que se pisaban en 11 secciones más

**Fecha:** 2026-12-17 10:05
**Tipo:** Documentación
**Requisitos:** Ninguno (orden del tablero de trabajo)

## Qué se hizo

Con el visto bueno de Alan a la prueba en «60 · Onboarding Sellers» (ver la entrada de las 09:15), se aplicó el mismo orden en el
resto de las secciones del FigJam `xdXZPedLkF2EelrSyUwPVK` donde había stickies que se tapaban unos a otros. Son **11 secciones
más**, con lo que quedan **12 ordenadas y 86 elementos movidos** en total (con la prueba).

**Método.** Cada pareja de stickies que se pisa se separa moviendo solo el de abajo (o el de la derecha si están en la misma fila)
lo justo para dejar **24 px** entre uno y otro, en su orden de lectura. Un movimiento no se acepta si el sticky saldría de su
sección, tocaría algo que antes no tocaba, o dejaría de estar sobre la captura que anota. Los adornos pequeños (pin, alerta,
círculo) viajan con su nota. Nada se movió sin respaldo: la posición de cada elemento antes y después está en el JSON.

**Verificación en cada sección:** 0 stickies que se pisan, ningún solape nuevo, nada fuera de su sección, los mismos elementos y los
mismos conectores unidos a los mismos extremos. Si algo fallaba, el script deshacía todo. Capturas antes y después revisadas a ojo
en las secciones que cabían en una pantalla.

| Sección | Stickies movidos |
|---|---|
| 60 · project sellers | 7 |
| 40 · prestamo totalplay | 2 |
| 30 · diagrama "deseado" WEB | 5 |
| 90 · NOTION backlog | 41 (de 53; había 26 parejas que se pisaban) |
| 90 · Sesión Christian | 1 |
| 90 · questions_weekly_planning | 3 |
| RF · MCP FIGMA/DS | 5 |
| 90 · REPOSITORIO GITHUB | 2 |
| 90 · Prototipo | 1 (hacia arriba, porque hacia abajo salía de su sección) |
| 60 · sesión dev 6/11/26 | 2 (la sección creció 700 px hacia abajo: son stickies de 2000 × 2000 px) |
| 01 · week 7 a 11 | 4 (la sección creció 200 px a la derecha, porque dos stickies ya sobresalían de su borde) |

Cuando una sección tuvo que crecer, solo creció hacia abajo o a la derecha y se comprobó que nada de lo que ya tenía se movió ni
que tocaba a otra cosa.

**Qué no se hizo:**
- **No se tocaron stickies de Jess.** El cálculo los trata como no movibles; en la práctica ninguno de los movidos es suyo.
- **«DU · NOTION backlog (copia)»** sigue con sus 26 parejas que se pisan: es copia de la de 90 y Alan decide si se borra.
- Flujos con flechas, tablas, imágenes y el mapa de actores de salud.
- Ordenar por color o autor: no hay leyenda de qué significa cada color.
- Los 5 stickies vacíos se quedan donde están.

## Qué se modificó

- Tablero FigJam: las 11 secciones de la tabla. No se movió ni borró nada más; las 67 tarjetas de lectura siguen sin tocar nada.
- `docs/figjam-scratchpad-orden-interno-respaldo.json`: ahora lleva las 12 secciones con la posición de cada nodo antes y después, y el
  tamaño antes y después de las dos que crecieron. Para deshacer una sección: poner a cada nodo su x e y de «antes» (y su tamaño
  anterior, si creció).
- `docs/figjam-scratchpad-mapa.md`: la nota del orden interior queda actualizada.

## Por qué

Una nota que tapa a otra no se lee, y quien llega nuevo al tablero no sabe que hay algo debajo. Separarlas con el menor movimiento
posible arregla eso sin cambiar la lógica de cada sección ni romper flechas.

## Qué queda pendiente

- **«90 · NOTION backlog»:** el sticky «Portabilidad solo para…» (`1:209`) se devolvió a su sitio original por indicación de Alan (entrada de las 09:45), así que vuelve a cruzarse con `1:227` y `1:228`.
- Las secciones que tienen algo asomando fuera de su borde se revisaron en la entrada de las 09:45; falta decidir qué se hace con los
  5 stickies vacíos.
- Avisar a Jess de que se movieron notas en secciones que ella también edita («60 · project sellers», «60 · sesión dev»…).
- Guardar una versión con nombre en FigJam; no se puede por API.
- Nada de esto está en un commit.
