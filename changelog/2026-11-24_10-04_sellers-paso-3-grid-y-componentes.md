# Sellers: Paso 3 · Documentos en el grid de Beto, con componentes de la librería y dos pantallas nuevas

**Fecha:** 2026-11-24 10:04
**Tipo:** Documentación
**Requisitos:** Ninguno (frente de sellers del portal Marketplace; ver `docs/sellers.md`)

## Qué se hizo

Correcciones que pidió Alan al Paso 3 en alta fidelidad. Están en el archivo «Portal de sellers» de
Jess (`0shmpyzTaVEg0duAzKitIF`), página «↳ Happy Path», sección `210:500`.

**Grid.** El contenido ya tenía el estilo `grid/drawer-desktop` de Shop — Foundations (8 columnas,
medianil de 20 y margen de 40), pero sus columnas no caían en él.
- El formulario ocupa 5 columnas (604.375).
- El panel «Puedes continuar después» ocupa 3 (354.625).
- La ilustración del panel se escaló en proporción, sin recortarla.
- Ambos van en una fila nueva, «columnas · 5 + 3 (grid/drawer-desktop)».
- La barra de avance se recalculó al ancho nuevo.

**«Guardar y salir».** Pasó de debajo de «Enviar a revisión» a una barra superior, a la derecha,
como en el wireframe.
- Es el botón `tertiary` del kit sin padding lateral, con el texto subrayado.
- Está en 6 pantallas; en 003.5 no va, porque los documentos ya se enviaron.

**Componentes alineados a la librería:**
- **Navbar.** El frame local de Jess se cambió por `navbar-primary` publicado (tipo=deafult), con
  «Salir». Con eso desaparecen los 7 textos sin estilo que tenía el chip de usuario.
- **document-row.** Las 38 filas usan el de Beto. No está publicado suelto, pero viene dentro de
  `document-workflow`, que sí está publicado, así que queda ligado a su archivo. La copia local se
  borró, porque ya no tenía instancias en el archivo.
- **Resultado:** quedan como componentes locales solo `step` y `edge`, el stepper del drawer de Jess.
  Todos los textos usan estilos de la librería.

**Pantallas nuevas** (Alan eligió estas dos):
- **003.2b Revisando tu documento** (`263:2121`): `dialog-modal` en estado loading.
  - Va entre elegir el archivo y «Documento listo»: la zona de carga de 003.2 lleva aquí, y a los
    1.5 s pasa a 003.3.
  - El botón «Seleccionar archivo» sigue llevando al error 003.2a.
  - Ese estado del componente no usa sus propiedades de texto, así que los textos se sobrescribieron
    a mano.
- **003.6 Guardamos tu avance** (`263:2379`): `dialog-modal` default.
  - Lo abre «Guardar y salir».
  - «Seguir subiendo» regresa a la pantalla anterior.
  - «Salir» lleva a 000.0 Bienvenida, porque no hay panel en alta fidelidad.

## Qué se modificó

- Figma «Portal de sellers»: las 7 pantallas del Paso 3, dos pantallas nuevas en la segunda fila de
  la sección y el frame de piezas borrado (`210:533`).
- Ningún archivo del repo, salvo este registro.

## Por qué

Alan pidió:
- alinear el Paso 3 al grid del drawer de escritorio;
- poner «Guardar y salir» como en el wireframe;
- usar lo que Beto ya publicó;
- revisar si al flujo de documentos le faltan pantallas para ser lógico.

## Para avisar a Beto y a Jess

- **document-row** no está publicado como componente suelto; se usa a través de `document-workflow`.
- **El stepper del drawer** (`step`/`edge`) es local de Jess y tiene 7 pasos. El `registration-stepper`
  publicado es horizontal y tiene 6, con otros nombres. Falta una versión vertical o decidir cuál se
  queda.
- **No hay estilo ni componente de enlace.** «Guardar y salir» usa `tertiary` con subrayado.
- **`dialog-modal` no tiene espacio para `file-upload`.** Por eso el modal «Sube un documento» sigue
  armado con sus tokens.
- **En estado loading, `dialog-modal` no toma sus propiedades de texto.**
- **No hay barra de avance publicada.** La del Paso 3 es local.
- **Las pantallas de Jess de los pasos 1 y 2** tampoco caen en las 5 + 3 columnas. No se tocaron.

## Corrección del mismo día: filas recortadas y lista con document-workflow

Alan vio las filas de documento cortadas a la derecha.
- **Causa:** al clonarlas, 003.2b y 003.6 quedaron sueltas en la página, fuera de la sección del Paso
  3. Quedaron encimadas sobre el Paso 2 de Jess, encima de 002.1.3. Ahora están dentro de la sección,
  en la segunda fila (y 2150).
- **Lista según la documentación del kit:** document-row dice «para listas, usar Document Workflow».
  - Cada lista se armó con `document-workflow` publicado. Como cada instancia trae máximo 3 filas, hay
    varias instancias apiladas con el mismo espacio de 16 que usa el componente:
    - persona física: 2 / 2 / 2;
    - persona moral: 3 / 2 / 3.
  - Las filas recuperan el alto del kit, 132 en lugar de 90.
  - La nota del INE, o de la identificación en persona moral, pasó a ser el aviso contextual del
    grupo, sin botón de cierre.
  - Las interacciones de las filas se conservaron.
- **Para avisar a Beto:** `document-workflow` solo trae 3 filas. Para listas de 6 u 8 documentos
  convendría que tuviera más filas, o un slot.

## Pendiente

- Las pantallas que Alan no eligió:
  - confirmar el envío a revisión;
  - ver el documento, porque «Ver» sigue sin destino;
  - la ruta de persona moral con 8 documentos en «listo» y «todos listos».
- La lista de documentos contra la de Marilu, el tiempo de revisión y la vigencia del estado de cuenta
  siguen por decidir.
