# Carpeta de login, registro, crédito Totalplay y plazos fijos

**Fecha:** 2026-12-15 10:38
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan pidió revisar todas las transcripciones con dos objetivos. El primero, comprobar si están los dailies
de diciembre. El segundo, ubicar las que hablan de cuatro temas: login y registro, Préstamo Totalplay,
plazos fijos y registro escalonado.

- **Tres transcripciones nuevas en `transcripciones web/`.** Estaban solo en la carpeta de Descargas:
  - `Daily temporary Transcript 03dic26.txt`: el daily del 3 dic.
  - `Experiencia de pagos a plazos Transcript.txt`: la demo de Alex del 10 dic. En el daily del 14 dic
    se había dado por perdida.
  - `MVP pt 3 Transcript.txt`: la sesión de salud del 11 dic.
- **Carpeta nueva `login-registro-creditototalplay-plazosfijos/`:**
  - `transcripciones/` tiene copias de las 17 sesiones que tocan esos temas, del 28 sep al 15 dic,
    con la fecha al inicio del nombre.
  - `capturas-plazos-fijos/` tiene las 8 capturas de la demo de plazos fijos del 10 dic. Alan pidió
    moverlas desde la carpeta `Plazos fijos/` de la raíz, que quedó vacía y se quitó.
  - `README.md` tiene:
    - el índice por tema;
    - lo que se dijo de cada tema en diciembre;
    - qué dailies de diciembre tienen transcripción;
    - los pendientes.
  - Alan pidió el nombre «login/registro/creditototalplay/plazosfijos». Se usaron guiones porque «/»
    no se puede usar en el nombre de una carpeta.
- **Hallazgos que deja el README:**
  - Hay dos cosas distintas llamadas «plazos»: los plazos de 3, 5 y 7 del Préstamo Totalplay, y los
    plazos fijos con tarjeta bancaria.
  - Roberto lleva los plazos fijos con bancos, no el préstamo (Alex, 15 dic). El 7 dic, Jess había
    dicho que era el dueño del crédito.
  - Para probar el préstamo, el área de crédito tiene que «sembrar» la cuenta de prueba; hay que
    pedírselo a Julio.
- **Dailies de diciembre sin transcripción:**
  - 2 dic: no hubo daily; hubo un «Repaso de entrega».
  - 8 dic: se grabó como «Handoff UX y trazabilidad CLP».
  - 11 dic: se grabó como «Flujo ODI y responsabilidades de diseño».
  - Esos tres solo tienen el resumen de Read AI.
  - 10 dic: no se grabó daily.

## Qué se modificó

- `transcripciones web/`: 3 transcripciones nuevas.
- `login-registro-creditototalplay-plazosfijos/README.md`: archivo nuevo.
- `login-registro-creditototalplay-plazosfijos/transcripciones/`: 17 copias.
- `login-registro-creditototalplay-plazosfijos/capturas-plazos-fijos/`: las 8 capturas, movidas desde
  `Plazos fijos/`, que ya no existe.
- `CLAUDE.md`: la estructura de carpetas incluye la carpeta nueva, y el rango de `transcripciones web/`
  llega al 15 dic.

## Por qué

Esta semana el foco de Alan es la auditoría de login y registro hasta el checkout y el discovery de
crédito. Así lo dijo Jorge en el daily del 14 dic. El 16 dic hay sesión con Cris y Roberto, y las fuentes
estaban repartidas entre dos carpetas del repo y Descargas.
