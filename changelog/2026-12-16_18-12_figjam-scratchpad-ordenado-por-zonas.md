# FigJam «Scratchpad del sprint» ordenado por zonas

**Fecha:** 2026-12-16 18:12
**Tipo:** Configuración
**Requisitos:** Ninguno (cambio interno de organización del tablero de trabajo)

## Qué se hizo

Alan pidió ordenar el FigJam de verdad, no solo proponerlo (el mapa del 17:51 era una propuesta). Se aplicó en el tablero
`xdXZPedLkF2EelrSyUwPVK` con el acceso de Figma:

- **65 secciones movidas** a **11 contenedores de zona** (00 Índice, 01 Planeación semanal, 10 Catálogo y categorías, 30 Acceso y
  cuenta, 40 Checkout y pago, 60 Sellers, 70 Experiencias y salud, 80 Histórico, RF Referencia, DU Duplicados y 90 En pausa). Los
  contenedores son secciones de color, al fondo de las capas, con título y estado. Tres filas: lo vigente arriba, lo histórico, la
  referencia y los duplicados en medio, y lo que está en pausa abajo.
- **Renombrado** de cada sección con el prefijo de su zona (`NN · nombre`) y corrección de erratas («Perifiles», «genstióm»,
  «referecnia»).
- **351 elementos que estaban sueltos** movidos junto con la sección a la que pertenecen (51 cúmulos por cercanía y por
  conectores), para que no quedaran huérfanos. 62 unidades en total, 326 elementos movidos.
- **Contenedor 00 · ÍNDICE** con la lista de zonas (cada línea enlaza a su zona), las reglas de nombres y la referencia al mapa.
- Se **corrigieron tres asignaciones** al leer el texto de las secciones dudosas: el login de octubre son hallazgos del portal (van
  a 30, no a 80), «diagramas» es el perfilamiento progresivo de la app (90) y la «sección sin nombre y vacía» era una tarjeta de
  plan, «1. Decisiones y acceso» (90). La zona «Por clasificar» quedó sin secciones y se eliminó.
- Ninguna sección se copió, borró ni cambió de padre: **conservan su ID**, así que los enlaces de docs, Jira y Figma siguen
  funcionando.

## Verificación

- Antes de mover se guardó el estado original en `docs/figjam-scratchpad-layout-original.json` (416 elementos de primer nivel con
  posición y nombre, más las unidades movidas y los contenedores creados), porque `save_file_version` no funciona con FigJam.
- Primero se probó con una sola unidad; después se movieron las 62.
- Tras mover y tras crear los contenedores: **427 elementos de primer nivel** (416 + 11), las 65 secciones siguen en el primer nivel
  con el mismo número de hijos, ninguna fuera de su zona ni solapada con otra. Captura revisada del índice y del tablero completo.
- **Una diferencia:** la sección «mi totalplay» (356:10330) tiene 2 hijos más que en el volcado de una hora antes. El total de
  primer nivel no cambió, así que no fue el movimiento: alguien la editó mientras tanto.

## Qué cambió Alan después (analizado a las 18:40)

Alan ajustó el tablero por su cuenta y pidió revisarlo antes del commit. Se leyó y se comparó con lo que dejó Claude:

- **Todo quedó dentro de los contenedores:** de 427 elementos de primer nivel pasó a 17 (11 contenedores y 6 sueltos).
- **Todo el conjunto se corrió 55,744 px a la izquierda** y **70 pasó a quedar debajo de 10**, no a la derecha.
- **Cinco secciones y el contenedor 70 se re-crearon** (copiar y pegar), así que **tienen ID nuevo**: `1:449`→`1019:16855`, `1:569`→`1019:16973`, `77:4761`→`1019:15227`, `122:8878`→`1019:15243`, `972:14826`→`1019:18509` y `1024:15093`→`1019:18506`.
- **El login de octubre pasó a 90 · En pausa** («login/registro_Cliente nuevo / no Totalplay» y «Login/LEGACY»). «Registro» ya no aparece.
- **Los 36 conectores estirados ya no existen** y no queda ninguno largo (salvo los 2 normales de DU v3), así que el problema visual quedó resuelto.
- Ninguna de las 59 secciones que conservan su ID cambió de nombre.

## Arreglos aplicados después (noche)

Alan pidió aplicar el plan para dejar lo anterior limpio. Se hizo sin borrar nada y conservando los IDs:

- **Seis piezas devueltas a 60:** «Onboarding Sellers», «Inventario de información a solicitar», 2 stickies y 2 conectores, a la derecha de v5 y sin solapes. Los conectores no se estiraron.
- **99 elementos devueltos a su sección:** 34 a «sesión dev 6/11/26», 47 a «v5 · diagrama de sellers» y 18 a «Paso 3 · Documentos». Posición absoluta intacta (0 desviaciones de más de 1 px). «Lo que recordamos» vuelve a sus 22 hijos.
- **Tres copias apartadas en DU** como «DU · … (copia)»: «Login/LEGACY» (la de 30), «hallazgos · rendimiento» (la de 80) y «Check out» (la de 90). Se quedaron las de 90, 30 y 40 respectivamente. DU se ensanchó de 36,300 a 46,647 px.
- **Índice 00:** la línea de 70 apunta al contenedor nuevo (`1019:18506`; antes apuntaba a uno que ya no existía) y los conteos de 30, DU y 90 quedaron en 8, 7 y 26.

**Verificación:** 11 elementos de primer nivel, 67 secciones (1 · 2 · 8 · 4 · 5 · 1 · 9 · 4 · 7 · 26), ningún solape entre contenedores y ningún conector largo salvo los 2 normales de DU v3. Captura final revisada.

## Qué queda pendiente

- **Enlaces con ID viejo fuera del repo** (Jira, Notion, Figma): ya no abren. Dentro del repo se corrigieron dos: `docs/perfilamiento-progresivo.md` y `docs/roadmap.md`.
- **Avisar a Jess**, y **guardar una versión con nombre** desde FigJam (`save_file_version` no funciona con FigJam): quedan el historial de FigJam y el respaldo del repo.
- **Decidir si se borran** las tres copias de DU y las versiones anteriores.

## Qué se modificó

- `docs/perfilamiento-progresivo.md` y `docs/roadmap.md`: un ID de FigJam actualizado en cada uno (`77:4761`→`1019:15227`, `972:14826`→`1019:18509`).
- `docs/figjam-scratchpad-mapa.md`: pasa de propuesta a **aplicado**: qué se hizo, qué cambió Alan después, los arreglos aplicados, lo pendiente, el mapa de las 67
  secciones con nombre de antes y de ahora, decisiones por confirmar y cómo se deshace.
- `docs/figjam-scratchpad-layout-original.json` (nuevo): respaldo del estado original, con la tabla de IDs re-creados, los cambios de Alan y los IDs de los arreglos aplicados.
- `docs/README.md`: fila del mapa actualizada y fila nueva para el respaldo.
- El FigJam: ver arriba.

## Por qué

El tablero mezclaba tres épocas en un lienzo de más de 145 mil px, con duplicados, erratas y 351 elementos sueltos. Era difícil
recorrerlo y encontrar lo vigente. Ahora cada cosa vive en la zona que corresponde a su estado y a su etapa del recorrido de
compra, con la misma numeración que `portal-web/`.
