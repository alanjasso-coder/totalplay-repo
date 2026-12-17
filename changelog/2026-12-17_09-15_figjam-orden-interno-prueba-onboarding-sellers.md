# Orden interior del FigJam: prueba piloto en «60 · Onboarding Sellers»

**Fecha:** 2026-12-17 09:15
**Tipo:** Documentación
**Requisitos:** Ninguno (orden del tablero de trabajo)

## Qué se hizo

Alan preguntó si se podía ordenar mejor el interior de cada sección del FigJam `xdXZPedLkF2EelrSyUwPVK`. Primero se midió, sin
tocar nada, cómo está cada una por dentro: en las 20 secciones con más stickies, **11 tienen notas que se pisan** (12 con la copia
en DU), 6 tienen algo asomando fuera de su borde y el resto está ordenado o son flujos, tablas e imágenes que no conviene mover.
Todos los conectores medidos están pegados a figuras por sus dos extremos, así que mover figuras no rompe las flechas.

Con una copia local del tablero ya guardada por Alan, se hizo una **prueba en una sola sección**, «60 · Onboarding Sellers»
(`439:11113`):

- Tenía tres pilas de stickies en cascada que se tapaban unas a otras (10 pares que se pisaban).
- Se movieron **solo en vertical** (la x de cada nota no cambió), en su orden de lectura y con 24 px de espacio entre una y otra.
  Son 10 stickies más 3 adornos (un pin, un círculo rojo y una alerta) que viajaron con la nota a la que acompañan.
- Resultado: 0 stickies que se pisan, sin solapes nuevos, nada fuera de la sección, los mismos 36 elementos y los mismos
  conectores unidos a los mismos extremos. Capturas antes y después revisadas a ojo: todas las notas se leen completas y la
  forma en cascada se conserva.
- Los stickies que están sobre una captura y los adornos no se tocaron, salvo los tres que acompañan a una nota movida.

## Qué se modificó

- Tablero FigJam: la sección «60 · Onboarding Sellers», como se describe arriba. No se movió ni borró nada más.
- `docs/figjam-scratchpad-orden-interno-respaldo.json` (nuevo): posición de cada nodo movido antes y después, para deshacerlo
  poniendo a cada uno su x e y de «antes».
- `docs/figjam-scratchpad-mapa.md` y `docs/README.md`: nota y fila nuevas.

## Por qué

En una cascada, cada nota tapa la parte de abajo de la anterior y el texto largo no se lee. Separarlas sin cambiar su orden ni su
posición horizontal arregla eso con el menor cambio posible. Se hizo primero en una sección para que Alan vea el resultado antes
de repetirlo en las demás.

## Qué queda pendiente

- Que Alan revise la sección y diga si el estilo le sirve. Si sí, repetirlo en las otras 10 con stickies que se pisan (la más
  grande, «90 · NOTION backlog», necesita otro método porque sus notas viven dentro de bloques temáticos) y agrandar las 6
  secciones que tienen algo fuera de su borde (esta no era una de ellas).
- Avisar a Jess antes de mover notas suyas: en «60 · project sellers» 52 stickies son de ella.
- Los 5 stickies vacíos (en «30 · diagrama deseado WEB», «90 · questions_weekly_planning» y «RF · MCP FIGMA/DS») se dejan donde
  están; Alan decide si se borran.
- No se ordena por color ni por autor mientras no haya una leyenda de qué significa cada color.
- Nada de esto está en un commit.
