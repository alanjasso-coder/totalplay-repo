# Estilo navideño del carrusel y nombres en las tiendas oficiales · Deportes nivel 2

**Fecha:** 2026-12-11 09:22
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan marcó dos ajustes en el nivel 2 de Deportes (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, frame
`1193:14011`):

- **Tarjeta de apoyo del carrusel «Para empezar a moverte»** (`1193:14449`, «Vive la aventura en
  equipo»): pasa a estilo navideño, como la de «Más planes, más risas, más tú» del nivel 1. Imagen
  nueva generada con IA: el mismo equipo caminando al atardecer, ahora con gorros rojos, luces y
  adornos rojos y dorados. Lleva el mismo degradado rojo oscuro de abajo que la tarjeta del nivel 1,
  copiado de ella. El texto de la tarjeta no cambió.
- **Tiendas oficiales** (`tienda/Sportium` `1193:14600` y `tienda/Gotchamanía` `1193:14601`): el
  nombre no se leía porque la etiqueta del componente iba encima de la foto. Se siguió el ejemplo de
  Tecnología, donde el nombre va dentro de la imagen y no hay etiqueta encima. Cada tarjeta lleva
  una imagen nueva generada con IA con el nombre integrado arriba a la izquierda, en blanco y en
  mayúsculas. La etiqueta del componente se **ocultó**, no se borró, y las instancias de la
  librería siguen intactas.
- La nota del nivel 2 refleja los tres cambios.

## Archivos modificados

- Figma Navegabilidad, nivel 2 `1193:14011`: tarjeta de apoyo `1193:14449` (imagen y degradado),
  tiendas `1193:14600` y `1193:14601` (imagen y etiqueta oculta) y nota `1195:14271`.
- `img_tpshop/experiencias/deportes/`: `media_vive-la-aventura-en-equipo_navidad.png`,
  `tienda_sportium.png` y `tienda_gotchamania.png` (la imagen anterior de la tarjeta de apoyo
  sigue guardada).
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Banners reales fuera del nivel 2:** las tarjetas de tienda ya no usan los banners del Shop. El
  banner real de Sportium sigue en la tienda (`1203:14805`), así que el conteo de imágenes
  repetidas entre pantallas quedó en cero: 87 imágenes distintas entre el nivel 1, el nivel 2 y la
  tienda.
- **Nombres como texto de imagen:** los nombres de las tiendas están dibujados por la IA en la
  imagen. No son los logos oficiales (los logos oficiales siguen en «Marcas destacadas»). Si
  Sportium o Gotchamanía entregan banners con su nombre, se cambian por esos.
- **Referencia de Tecnología:** el CLP de referencia ya no está dentro del frame «Sportium», así que
  no pude compararlo en esta pasada. Me guié por la captura que Alan compartió.
- **Sin navidad en las tiendas:** el estilo navideño se aplicó solo a la tarjeta de apoyo, como se
  pidió. Las tarjetas de tienda mantienen colores neutros.
- **Verificación:** capturas de la fila del carrusel y de Tiendas oficiales, y un conteo de
  imágenes por hash entre las tres pantallas. No se revisó el prototipo.
- **Créditos de IA:** se usaron créditos de IA de Figma: 3 imágenes, una llamada cada una.

## Por qué

La etiqueta con el nombre sobre una foto ocupada era ilegible, y el nivel 1 ya estaba en la línea
navideña roja y dorada del Shop. Con el nombre dentro de la imagen, como en Tecnología, la tarjeta
se lee sin depender de la foto, y la tarjeta de apoyo queda en el mismo tono que el resto.
