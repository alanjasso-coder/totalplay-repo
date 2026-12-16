# Paso de dirección del registro: código postal primero y pin al final

**Fecha:** 2026-10-27 10:14
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se entregó el wireframe del paso de dirección del registro, el frente 2 de Alan en la planning del
2026-10-26. La primera versión empezaba por un buscador con coincidencias y el mapa, igual que Mi
cuenta › Agregar dirección hoy, y dejaba los datos para un segundo paso. Se reordenó a **código
postal → datos → pin**, en dos pantallas:

1. **Datos de la dirección.** «Usar mi ubicación» es un atajo opcional arriba. Debajo va el código
   postal, que completa alcaldía, ciudad y estado y deja solo las colonias de ese código. Después
   van calle, números, tipo de inmueble (campo nuevo, de la super app), alias precargado con «Casa»
   y referencias. El teléfono de contacto ya viene configurado con el celular que la persona capturó
   y verificó al inicio del registro, marcado como «Verificado»: no se vuelve a pedir, pero se puede
   cambiar si otra persona recibe. Si falta un dato obligatorio, no se pasa al mapa.
2. **Marca la entrada.** El mapa abre centrado en la dirección capturada, o en la colonia si no se
   ubica el punto exacto. La persona ajusta el pin y «Confirmar y continuar» lleva a «Crea tu
   contraseña», como hoy.

Hay un tercer wireframe con los errores del paso 1. Los errores de ejemplo son el número exterior y
el tipo de inmueble, porque el teléfono y el alias ya llegan llenos. Mi cuenta › Agregar dirección
pasa al mismo orden.

La ficha de Notion «Registro · Pedir la dirección con ubicación en el mapa y los mismos datos que Mi
cuenta» quedó en «Para revisión UX». Se reescribieron los bloques 2, 3 y 4 y se sustituyeron los
wireframes.

## Qué se modificó

- `docs/roadmap.md`: en «Frentes de Alan», punto 2, se añadió qué se entregó, el orden elegido y por
  qué, y que los PNG de la primera versión quedan descartados.
- `portal-web/fichas-checkout-cliente-nuevo.md`: en Checkout 3, punto 5, el formulario de
  Direcciones ya dice que el código postal completa alcaldía, ciudad y estado. Antes decía que lo
  hacía la colonia.
- `portal-web/recomendaciones-visuales/`:
  - Nuevos: `wireframe-registro-direccion-1-datos-de-la-direccion.png` y
    `wireframe-registro-direccion-2-marca-la-entrada.png`.
  - Sobrescrito: `wireframe-registro-direccion-3-errores.png`.
  - Se conservan como primera versión descartada: `wireframe-registro-direccion-1-ubicacion.png` y
    `wireframe-registro-direccion-2-datos-de-entrega.png`.
- Fuera del repo, la ficha de Notion citada arriba.

## Por qué

Alan propuso pedir primero el código postal, autocompletar parte de la dirección y dejar el pin al
final, porque genera menos fricción:

- Son 5 dígitos con teclado numérico y rellenan tres campos.
- Es el orden que el registro ya usa, así que el cambio sobre el portal es menor.
- Coincide con la captura manual de la super app (código postal → datos → «Marca la entrada»).
- El pin pasa de ser una búsqueda a una confirmación.

El teléfono no se vuelve a pedir porque el registro ya lo capturó y lo verificó con el código. Así
lo pidió Alan.

Mi cuenta adopta el mismo orden porque la ficha autorizada «La dirección capturada en el registro no
se guarda…» pide el mismo formulario y el mismo orden en el registro y en Mi cuenta.

Depende de Sistemas convertir la dirección capturada en un punto del mapa para centrarlo.
