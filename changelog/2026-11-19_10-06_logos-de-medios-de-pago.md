# Logos reales de los medios de pago en las propuestas de Métodos de pago

**Fecha:** 2026-11-19 10:06
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La pieza nueva:** `mp/logo-marca` (`3775:5851`), con cuatro variantes en vectores editables y sin
  enlaces externos. Está en el tablero «piezas v2» de marketplace-UX-UI-refinement.
  - **Visa:** logo de 2021.
  - **Mastercard:** el símbolo, que es su marca de aceptación.
  - **American Express:** el Blue Box.
  - **BAZ:** redibujado del PDF.
- **De dónde salen:**
  - Visa, Mastercard y American Express, de Wikimedia Commons. Alan pidió bajarlos solo para mostrar.
  - BAZ no tiene un logo oficial descargable, así que se redibujó como en el PDF y está por confirmar
    con marca.
- **Dónde se pusieron:** en lugar de 51 marcadores grises, en todas las propuestas de la página 09.

  | Propuesta | Marcadores cambiados |
  |---|---|
  | v1 | 15 |
  | v2 | 16 |
  | Alternativa sin BAZ | 9 |
  | v4 | 3 |
  | v5 | 3 |
  | Frame suelto «escritorio 1281» | 5 |

  No se tocaron los componentes de los tableros de piezas.
- **Revisión con capturas:**
  - **El fallo:** en la v1 y en el frame suelto, la tarjeta de BAZ mostraba también el logo de
    Mastercard. Venía de un marcador que en esa copia de la v1 estaba visible.
  - **Cómo quedó:** al ir a ocultarlo ya no estaba. Alguien lo quitó en Figma mientras se trabajaba.
    La comprobación final confirma que todas las tarjetas de BAZ muestran solo su logo.
- **Un cambio de nombre:** en la v5, la fila «logos (marcadores: faltan los logos reales)» pasó a
  llamarse «logos».
- **Lo que cambió en el archivo y no fue esta sesión:**
  - volvieron la v1 y la v2, con otros IDs;
  - aparecieron la v4, la v5 y el frame suelto;
  - la v3 ya no está, y Alan decidió dejarla así.

## Qué se modificó

- `Footer/README.md`: estado y la sección nueva «Logos de los medios de pago».
- `Footer/05-ui-kit.md`: la fila de logos.
- `Footer/08-metodos-de-pago-v3.md`: estado (la v3 ya no está en el archivo).

## Por qué

Alan pidió poner en todas las propuestas los logos que deben llevar, buscándolos en internet.
Guardarlos en una carpeta del repo queda para después.
