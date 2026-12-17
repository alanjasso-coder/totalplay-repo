# FigJam «Scratchpad del sprint»: el board de la auditoría experta y la sesión de financiamiento, con el mismo tratamiento que el resto

**Fecha:** 2026-12-17 10:44
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Alan preguntó si la transcripción de «Financiamiento y experiencia de compra» estaba en el FigJam (no estaba: solo en el repo) y pidió dos cosas: una sección nueva para esa sesión, y que un board nuevo que creó en el tablero recibiera lo mismo que las demás secciones.

- **Sección nueva «40 · financiamiento y experiencia de compra · 16 dic»** (`1086:16701`), en la zona 40, debajo de «40 · prestamo totalplay» (las notas de Alan, que no se tocaron):
  - 13 notas en tres columnas: verde, prioridad de los medios de pago y plazo por defecto; azul, reglas del onboarding y cómo conseguir cuentas de prueba; amarillo, por validar y lo que sigue.
  - Cada nota es una sola idea y se comprobó contra la transcripción, el roadmap y el discovery. Las cifras de Cris (94 %, tickets de 1,000 y 4,000) van marcadas como de memoria y sin fuente. La nota del botón de Azteca avisa de que la grabación confunde el nombre del banco.
  - Lleva su tarjeta de lectura en ámbar («EN REVISIÓN · BORRADOR»), porque es un resumen redactado a partir de la transcripción y falta que Alan lo confirme.
  - Las notas no llevan nombre de autor visible (se crearon por API).
- **Board «Auditoria Login/registro/checkout Dic 26»** (`1058:16957`, creado por Alan): detecté de qué trata (la auditoría experta del 17 dic: portada, tabla de 20 hallazgos, qué cambió desde noviembre, lo que es para TI y cuatro filas de pantallas, F1 a F4, con 42 capturas) y le di lo mismo que a las otras 67 secciones:
  - nombre con el prefijo de zona: «30 · Auditoria Login/registro/checkout Dic 26»;
  - movido a la zona 30, debajo de todo lo demás (estaba suelto, debajo de la zona 60). La zona 30 creció de 25,214 × 23,846 a 30,824 × 45,004 px;
  - tarjeta de lectura en verde («VIGENTE · BORRADOR»), encima.
- **Índice por preguntas:** dos enlaces nuevos (de 33 a 35), uno en «¿Qué se encontró en la auditoría de diciembre?» y otro en «¿Qué se sabe del Préstamo Totalplay?».
- **«Cuándo entrar» de las zonas 30 y 40:** el texto menciona ahora la auditoría experta y la sesión de financiamiento. Las dos cajas pasaron a alto automático y siguen alineadas por abajo.
- **Corrección menor:** el rótulo de la tercera columna se cortaba («Por validar y lo que sig…»); quedó «Por validar».

**Verificación:** ensayo previo de cada paso (un script que falla se revierte entero), y después, con el tablero ya cambiado: 0 elementos existentes movidos, 0 cruces con nada de la zona (300 px de holgura), los 374 elementos del board siguen dentro de él y con el mismo tamaño, 69 secciones y 69 tarjetas sin ninguna huérfana, 23 nodos de primer nivel (los mismos de antes, contando el rectángulo «image 537» que no es de este paso). Se revisaron capturas de la sección, las dos tarjetas, las zonas 30 y 40 y el índice. Los enlaces del índice resuelven (se comprobó su destino y que los antiguos no cambiaron).

## Qué se modificó

- **FigJam «Scratchpad del sprint»** (`xdXZPedLkF2EelrSyUwPVK`): lo anterior. No se borró nada ni se movió nada que ya estuviera dentro de las zonas.
- `docs/figjam-scratchpad-fichas.md`: las dos fichas nuevas (69 en total), los dos enlaces del índice, los dos «cuándo entrar», una pregunta por sección nueva en «Preguntas para Alan» y la nota de lo colocado.
- `docs/figjam-scratchpad-fichas-tarjetas.json`: las dos tarjetas (69), 35 enlaces en el índice y un bloque `ajustes_2026-12-17_tarde`.
- `docs/figjam-scratchpad-mapa.md`: apartado «Dos secciones nuevas», una fila nueva en las tablas de las zonas 30 y 40, el total de 69 y el paso para deshacerlo.
- `docs/figjam-scratchpad-auditoria-y-financiamiento-respaldo.json` (nuevo): IDs, posición antes y después, textos cambiados y cómo deshacerlo.
- `docs/README.md`: fila del respaldo nuevo y cifras de 67 a 69.
- `portal-web/30-acceso-y-cuenta/README.md`, `portal-web/30-acceso-y-cuenta/auditoria-experta-acceso-y-compra.md` y `docs/roadmap.md`: mencionan que el tablero de la auditoría también está en el Scratchpad, zona 30.
- `portal-web/40-checkout-y-pago/README.md`: enlace a la sección de financiamiento.

## Por qué

Quien abra el Scratchpad tiene que encontrar la sesión de financiamiento y la auditoría más reciente donde las buscaría (acceso y cuenta, checkout y pago), con su tarjeta que diga qué son y en qué estado están, igual que el resto. Dejar el board suelto, debajo de la zona 60, lo habría hecho invisible para el índice y para la lógica de zonas que se acordó.

## Qué queda pendiente

- **Confirmar con Alan:** si el board de la auditoría es copia del FigJam `eH03dJnjau0Jwc2WFo0AfA` (la portada y las secciones coinciden, pero no se compararon una a una) y cuál de los dos se mantiene; y si las 13 notas del financiamiento son las que quiere conservar. Las dos preguntas están en `docs/figjam-scratchpad-fichas.md`.
- Guardar una versión con nombre desde FigJam (no se puede por API), por ejemplo «Auditoría y financiamiento · 17 dic».
- Lo que ya estaba pendiente del tablero sigue igual: las 4 secciones con algo fuera de su marco, los 5 stickies vacíos, las copias de DU y el rectángulo «image 537» (`1058:16183`).
- Commiteado el 17 dic por la tarde, junto con el resto de los cambios del día; se subió solo a GitHub.
