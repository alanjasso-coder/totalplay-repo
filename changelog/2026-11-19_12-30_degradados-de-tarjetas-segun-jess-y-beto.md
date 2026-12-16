# Degradados de las tarjetas de método según Jess y Beto

**Fecha:** 2026-11-19 12:30
**Tipo:** Fix
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La regla:** en la daily del 18 nov, Jess y Beto pidieron que los degradados vayan de 500 a 300 del
  color, con el tono oscuro a la izquierda y a 45°, como los estilos de Foundations
  (`gradient/alert/info/45`). Las tarjetas de método tenían el degradado invertido, de 100 a 500.
- **Dónde se aplicó:** se copiaron los degradados de la v5, ya corregidos y ligados a las variables
  `yellow`, `pink` y `purple` 500 y 300, a las cabeceras de las dos piezas:
  - `mp/method-card` (`3760:969`), con 3 variantes;
  - `mp/method-card-v2` (`3693:2152`), con 6 variantes.
- **Instancias:** sus 30 instancias en la v1, la v2, la alternativa sin BAZ y el frame suelto
  «escritorio 1281» heredan el cambio; ninguna tenía el relleno sobrescrito.
- **Contraste del título:** está en Manrope SemiBold 24, que cuenta como texto grande. Sobre los
  extremos del degradado da:
  - amarillo, 15.75:1;
  - rosa, 5.14:1;
  - morado, 3.41:1.

  Todos pasan 3:1.
- **Slide 2/3 del deck de estatus** (`1ivXvj9TTNIR55ATcQAvWe`): se volvió a exportar la captura de
  la v2 y se reemplazó.

## Qué se modificó

Nada del repo, salvo esta entrada y la memoria. Los cambios están en Figma.

## Por qué

Es la convención de degradados del UI kit, señalada por Jess y Beto. Se cita en
`Footer/09-metodos-de-pago-v4.md` y en la transcripción «Avances de Sellers y Marketplace».
