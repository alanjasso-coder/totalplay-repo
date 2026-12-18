# Las transcripciones de las sesiones se suben a GitHub

**Fecha:** 2026-12-17 18:49
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **Se subieron los textos de las 57 sesiones** de `fuentes/transcripciones/` (2.6 MB), con su `_indice.md`
  por fecha, frente y nombre original. No se movió ni se renombró nada: la carpeta ya estaba ordenada
  (`AAAA-MM-DD_tema.txt`, orden alfabético = cronológico).
- **Se subieron las 2 grabaciones de la presentación de líderes** que viven en
  `Presentación líderes 2026/transcripciones/` (11 y 12 nov). El índice ya las enlaza como «Dos sesiones que
  viven fuera de esta carpeta»; se quedan donde están porque sus README las citan por esa ruta.
- **Siguen fuera de GitHub** las 19 copias idénticas de `fuentes/transcripciones/_duplicados/`: el original ya
  está en la carpeta de arriba. Solo viven en la máquina de Alan.
- **Revisión previa.** Se buscó en los 57 textos, con salida enmascarada: teléfonos, correos, números de tarjeta
  o cuenta (13 a 18 dígitos), RFC, CURP, contraseñas o claves con valor, ligas con token y claves de Figma, GitHub
  u otros servicios. **No apareció ninguna coincidencia.** Se probó el buscador con cadenas de ejemplo para
  comprobar que detecta. Una búsqueda de frases como «confidencial» o «no lo compartas» dio un solo resultado y
  era una instrucción de nomenclatura («no lo pongas como crédito, ponlo como préstamo»), no una petición de reserva.
- **Documentación al día.** Se quitó la regla del `.gitignore` (queda solo la de `_duplicados`, más una
  excepción para las 2 transcripciones de líderes) y se corrigieron los pasajes que decían que no se subían:
  `AGENTS.md`, `CLAUDE.md` (regla de consulta, ahora con aviso de privacidad y de etiquetas de hablante
  dudosas), `COMO-CONSULTAR.md`, `README.md`, `docs/roadmap.md`, `docs/perfilamiento-progresivo.md`,
  `portal-web/40-checkout-y-pago/README.md`, `fuentes/transcripciones/_indice.md` y el README de `_duplicados`.

## Qué se modificó

- `.gitignore`
- `AGENTS.md`, `CLAUDE.md`, `COMO-CONSULTAR.md`, `README.md`
- `docs/roadmap.md`, `docs/perfilamiento-progresivo.md`
- `portal-web/40-checkout-y-pago/README.md`
- `fuentes/transcripciones/_indice.md`, `fuentes/transcripciones/_duplicados/README.md`
- Nuevos: los 57 `.txt` de `fuentes/transcripciones/` y los 2 de `Presentación líderes 2026/transcripciones/`

## Por qué

El 18 dic es el último día de Jeremy en el equipo. Las transcripciones eran la fuente de cada decisión y solo
estaban en su laptop; si devolvía el equipo, se perdían, y el repo mandaba a leerlas en una ruta que nadie más
tenía. Se había dejado fuera «porque contienen conversaciones internas»: el repo es privado y los 4 invitados son
parte del equipo o de Totalplay, y Jeremy decidió subirlas.

## Qué queda pendiente

- **Es difícil de retirar.** Una vez en el historial de git, quitar un texto exige reescribir el historial y
  forzar el push, que el hook de subida no hace solo. Si alguien pide retirar una sesión, hay que decidirlo aparte.
- **Los textos son internos.** Hablan de personas y de áreas de Multiplica y Totalplay. Quien los use con una IA debe
  hacerlo con la que su empresa permita. `COMO-CONSULTAR.md` ya trae el aviso general.
- **La etiqueta de quién habla puede estar mal** en las transcripciones automáticas (por ejemplo, Odi aparece a veces
  con otro nombre). Está dicho en el índice.
