# Fichas de lectura para las 67 secciones del FigJam «Scratchpad del sprint»

**Fecha:** 2026-12-16 22:46 (borrador) · 2026-12-17 (colocadas en el tablero)
**Tipo:** Documentación
**Requisitos:** Ninguno (documentación interna del tablero de trabajo)

## Qué se hizo

Alan pidió que cada sección del tablero fuera más descriptiva para que sus compañeros product designers entiendan qué hay en
cada una. Se leyó el contenido de las 67 secciones del FigJam `xdXZPedLkF2EelrSyUwPVK` (textos, stickies, tablas y autores) y,
para las que casi no tienen texto, se revisaron capturas. Con eso se redactó un **borrador** de:

- **67 fichas de lectura**, una por sección, siempre con los mismos campos: qué es, cómo se lee, estado y fecha, úsalo para,
  relacionado (documento del repo o sección que la reemplaza), quién la mantiene y confianza de la lectura.
- Un **código de color de estado**: verde vigente, ámbar en revisión, gris histórico o en pausa, rojo copia.
- Un **índice por preguntas** («si buscas… ve a…», 20 entradas).
- Un texto de **cuándo entrar** para cada una de las 10 zonas.
- Una lista de **40 preguntas para Alan** con lo que no se pudo saber leyendo el tablero (fechas, estados, si algo ya está en
  Notion o Jira). Donde no se sabía, la ficha dice «por completar: Alan»; no se inventó nada.

**El 2026-12-17, con el visto bueno de Alan al plan, se colocó todo en el FigJam** (además del `.md`):

- **67 tarjetas**, un grupo `FICHA · <id de la sección>` por sección, dentro del mismo contenedor de zona que su sección, con banda
  de color del estado y la marca «BORRADOR · ficha de lectura». 59 quedaron encima de su sección; **8 no cupieron encima** sin
  tapar algo y se pusieron en el hueco libre más cercano (10 · correcciones CLP, 30 · hallazgos · naming, 30 · hallazgos ·
  rendimiento, 70 · Mapa de actores · Salud, tres cajitas de la zona 80 y 90 · Perfiles). Cuáles y dónde: en el documento.
- **Sección `00 · ÍNDICE POR PREGUNTAS`** debajo del contenedor 00, con 20 preguntas y 33 enlaces a las secciones, más un aviso
  que enlaza a ella dentro del 00.
- **10 textos «Cuándo entrar / Ojo»**, uno encima de cada contenedor de zona.
- Verificación: 67 tarjetas, una por sección y con el ID de su sección guardado; ninguna tapa otro elemento; todas dentro de su
  contenedor; los 67 enlaces de «Relacionado» y los 33 del índice abren nodos que existen; los conteos de secciones por zona no
  cambiaron (1 · 2 · 8 · 4 · 5 · 1 · 9 · 4 · 7 · 26). Capturas de una tarjeta de 90, una de DU, el índice y un aviso de zona
  revisadas a ojo: se leen.
- **No se movió ni se borró nada** de lo que ya había en el tablero.

## Qué se modificó

- `docs/figjam-scratchpad-fichas.md` (nuevo): las 67 fichas, el índice, el «cuándo entrar», las 40 preguntas, dónde quedó cada
  cosa en el tablero y cómo actualizarla o quitarla. Es la fuente de verdad del texto de las tarjetas.
- `docs/figjam-scratchpad-fichas-tarjetas.json` (nuevo): IDs de las 67 tarjetas, de la sección del índice, del aviso del 00 y de
  los 10 avisos de zona, con el lugar de cada tarjeta.
- `docs/figjam-scratchpad-mapa.md`: sección nueva «Después: fichas de lectura» (el tablero pasa de 11 a 22 elementos de primer nivel).
- `docs/README.md`: filas nuevas para el documento y el JSON.
- Tablero FigJam `xdXZPedLkF2EelrSyUwPVK`: lo descrito arriba.

## Por qué

Una sección con un nombre corto no dice si es vigente, histórica o una copia, ni cómo leerla; quien llega nuevo al tablero tiene
que abrir cada una para saberlo. Las tarjetas dejan eso por escrito en el mismo lugar. Se marcan como **borrador** porque varias
fechas y estados son lectura del contenido y no datos confirmados: una tarjeta equivocada en un tablero compartido confunde más
que no tener ninguna, y la marca avisa a quien la lea.

## Qué queda pendiente

- Que Alan responda las 40 preguntas del final del documento. Con eso se corrige el `.md`, se actualizan las tarjetas por su ID
  y se quita «BORRADOR» de las que queden confirmadas.
- **Avisar a Jess** (y a quien más edite el tablero) de que hay tarjetas nuevas y de que no deben moverse de su contenedor.
- Guardar una versión con nombre en FigJam («Orden por zonas + fichas · 17 dic»); no se puede hacer por API.
- Si Alan pasa los enlaces de Notion y Jira de cada sección, agregarlos al campo «Relacionado».
- Decidir qué hacer con las 8 tarjetas que no quedaron encima de su sección (por ejemplo, una sola ficha compartida para las seis
  cajitas angostas de la zona 80).
- Nada de esto está en un commit.
