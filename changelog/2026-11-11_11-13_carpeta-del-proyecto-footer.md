# Carpeta del proyecto Footer

**Fecha:** 2026-11-11 11:13
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se creó `Footer/`, la carpeta del proyecto de mejora del footer del portal publicado
(totalplayshop.mx). Sigue la misma lógica de trabajo que el resto del portal. Reúne el levantamiento
de hoy, hecho sin sesión iniciada, en escritorio y en móvil:

- **Inventario:** los 23 enlaces, a dónde lleva cada uno y cómo abren.
- **Contenido de los PDF:** la lectura de los seis PDF del footer, con la tabla de contradicciones.
- **Hallazgos:** 16 hallazgos con un ID fijo (F-01 a F-16), su evidencia y su estado.
- **Contexto:** lo ya acordado sobre el footer en las sesiones, con fecha y fuente; los requisitos
  legales que lo tocan, según la skill `experto-marketplace`, y los cruces con sellers y con el
  checkout.
- **Capturas:** las del footer, del modal de la app y de los PDF.

El alcance del proyecto está **por definir**. El README de la carpeta deja la sección preparada.

## Qué se modificó

- `Footer/README.md`, `01-inventario.md`, `02-contenido-pdf.md`, `03-hallazgos.md` y
  `04-contexto.md` — **nuevos**.
- `Footer/capturas/` — 12 capturas, movidas desde `portal-web/capturas-footer/`.
- `portal-web/footer-inventario.md` — se retiró: era el borrador de esta misma sesión, y todo su
  contenido pasó a `Footer/`.
- `CLAUDE.md` y `README.md` — `Footer/` en la estructura de carpetas.

## Por qué

Alan va a ejecutar un proyecto sobre las secciones del footer y pidió una carpeta propia, con
estructura y lógica para que otra persona pueda consultarla. La información estaba en un solo archivo
suelto dentro de `portal-web/`.

## Actualización (mismo día): alcance acordado

Alan confirmó el alcance, que queda en `Footer/README.md` → "Alcance del proyecto":
- **Qué entra:** los 6 PDF y las 3 páginas legales.
- **Estructura:** un centro de ayuda.
- **Soluciones para Negocios:** se integra a la landing de sellers.
- **UI kit:** Shop — Components.
- **Contenido:** diseño propone y negocio valida.
- **Entregables:** Figma, fichas en Notion y prototipo.
- **Quién lo pidió:** Alex.
- **Fecha:** ninguna.

La fase actual es entender y planificar; todavía no se diseña.
