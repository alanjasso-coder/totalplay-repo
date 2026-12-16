# Tiendas oficiales de Deportes: solo la foto del banner y el logo · nivel 2

**Fecha:** 2026-12-11 09:40
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió dejar los banners reales de las dos tiendas oficiales, pero solo con el logo de cada una y
la imagen, sin precios ni otros elementos (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, nivel 2
`1193:14011`, tarjetas `1193:14600` y `1193:14601`):

- **Sportium:** la tarjeta usa solo la foto del banner «Venta Navideña», recortada de la zona sin
  texto, con el logo oficial arriba a la izquierda. Ya no aparecen «Venta Navideña», el precio de
  $499 ni la letra chica. Lleva un degradado oscuro suave a la izquierda para que el logo se lea.
- **Gotchamanía:** misma foto del banner con su logo oficial. Se quitó el letrero «COMPRA EXITOSA» de
  la pantalla del teléfono, rellenándola con el naranja liso del propio letrero. Quedan el logo del
  chaleco, la tarjeta y el icono de pago sin contacto, que son parte de la foto.
- La nota del nivel 2 (`1195:14278` y `1212:15177`) describe ahora las tarjetas como foto más logo.

## Archivos modificados

- Figma Navegabilidad, nivel 2: fills de `1193:14600` y `1193:14601`, y la nota `1195:14271`.
- `img_tpshop/experiencias/deportes/tiendas-reales/`: `sportium_tile_solo-logo.png`,
  `gotchamania_tile_solo-logo.png`, los dos pasos intermedios y `FUENTES.md` (sección nueva).
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Se resuelve el pendiente del precio.** La entrada anterior (`2026-12-11_09-34`) dejaba por
  confirmar el banner de $499 de Sportium frente a los $1,400 del Shop. Con el banner sin precio ya
  no hay nada que confirmar en esas tarjetas.
- **La pantalla del teléfono de Gotchamanía queda en blanco** (naranja liso). Si se prefiere, se
  puede recortar la foto para que el teléfono no se vea.
- **Sin créditos de IA:** esta ronda no generó imágenes; los recortes y la composición del logo se
  hicieron con `sips` y `ffmpeg` desde los archivos de las propias tiendas.
- **Pendiente, no tocado:** el carrusel «Paquetes 2026» de la tienda (`1203:15059`) repite en 14
  tarjetas la misma imagen real del Shop (la de «Sportium»). Las imágenes de L1 y L2 son distintas
  entre sí. Queda por decidir si se generan imágenes propias también ahí.
- **Verificación:** capturas de Tiendas oficiales y de cada tarjeta por separado. No se revisó el
  prototipo. Nada commiteado.

## Por qué

El banner completo traía una promoción ($499) que no coincide con el precio del Shop, y esa clase de
textos queda fuera de la tarjeta: aquí solo debe verse quién es la tienda. Con la foto y el logo
oficial, la tarjeta identifica a la tienda sin prometer nada que el prototipo no respalde.
