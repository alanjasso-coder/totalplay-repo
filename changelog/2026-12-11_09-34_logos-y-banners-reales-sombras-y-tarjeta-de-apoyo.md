# Logos y banners reales en las tiendas, sombras y tarjeta de apoyo · Deportes nivel 2

**Fecha:** 2026-12-11 09:34
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió tres ajustes más en el nivel 2 de Deportes (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`,
frame `1193:14011`):

- **Logos y banners reales en Tiendas oficiales.** Se buscó en la web si las tiendas tienen sus
  propios materiales. Ambas tienen sitio propio con logo y banners, y se usaron esos en lugar de las
  imágenes generadas de la pasada anterior:
  - **Sportium** (`1193:14600`): banner «Venta Navideña» de la portada de sportium.com.mx, recortado a
    la proporción de la tarjeta. El logo oficial ya viene en el banner, arriba a la izquierda.
  - **Gotchamanía** (`1193:14601`): recorte del banner «Ahora aparta tus boletos en línea» de
    gotchamania.com, con su logo oficial (512 px, fondo transparente) compuesto arriba a la
    izquierda, como los logos de marca de las tarjetas de Tecnología.
  - La etiqueta con el nombre del componente sigue oculta (no se borró).
- **Sombras cortadas.** Los cuatro bloques del nivel 2 recortaban su contenido y las tarjetas llegaban
  al borde, así que las sombras quedaban cortadas abajo y a los lados. Se desactivó el recorte en
  `carrusel-ultimas-piezas`, `tiendas-oficiales`, `marcas-destacadas` y `productos-destacados`. Al
  hacerlo asomaron las etiquetas «Patrocinado» de la librería bajo las dos primeras tarjetas del
  carrusel; se ocultaron (`1193:14455` y `1193:14477`), porque no hay dato de patrocinio.
- **Tarjeta de apoyo del carrusel con el estilo de «Más planes, más risas, más tú»** (nivel 1).
  Imagen nueva generada con IA en ese estilo: bokeh rojo, destellos dorados, dos máscaras de gotcha
  con gorro rojo, adornos y base roja brillante. Va con el mismo degradado rojo de la tarjeta del
  nivel 1, y el texto no cambió.
- La nota del nivel 2 recoge los cuatro cambios.

## Archivos modificados

- Figma Navegabilidad, nivel 2 `1193:14011`: tiendas `1193:14600` y `1193:14601`, tarjeta de apoyo
  `1193:14449`, los cuatro bloques sin recorte y la nota `1195:14271`.
- `img_tpshop/experiencias/deportes/tiendas-reales/`: logos oficiales, banners originales, las dos
  imágenes de tarjeta y `FUENTES.md` con las URL de origen.
- `img_tpshop/experiencias/deportes/media_vive-la-aventura-en-equipo_navidad-v2-estilo-nivel1.png`.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Actualizado después:** las tarjetas de tienda quedaron solo con la foto del banner y el logo, sin
  el precio de \$499 (ver la entrada \`tiendas-oficiales-solo-foto-y-logo\`).

- **El banner de Sportium trae un precio.** Anuncia «inscríbete por solo $499» y su letra chica dice
  que vale del 1 al 21 de diciembre de 2026. En el Shop, la inscripción de Sportium cuesta $1,400.
  Hay que confirmar con la tienda cuál se muestra antes de dejar ese banner. Hay otros tres banners
  en su portada, de 2022, que no traen precio (el del nadador, «¡Inscríbete!»).
- **Redes sociales:** su web enlaza Facebook e Instagram (`SportiumClub`), pero piden sesión y no se
  revisaron. La web de Gotchamanía no enlaza sus redes. La búsqueda web no encontró cuentas oficiales
  de ninguna de las dos.
- **Material de terceros:** los logos y banners son de las propias tiendas y sirven para el
  prototipo. Las URL exactas, las fechas y los recortes están en `FUENTES.md`.
- **Recortes:** el banner de Sportium pierde sus márgenes laterales (la letra chica queda cortada, no
  legible a ese tamaño). El de Gotchamanía muestra al jugador y su logo en el chaleco, sin el texto
  de «aparta tus boletos», que no cabe en la proporción de la tarjeta.
- **Marcas destacadas:** siguen con los logos del Shop.
- **Verificación:** capturas del nivel 2 completo, de Tiendas oficiales, del carrusel y de la
  cuadrícula, y una revisión de que ningún nodo visible sobresalga de sus bloques. No se revisó el
  prototipo.
- **Créditos de IA:** se usaron créditos de IA de Figma en 1 imagen (la tarjeta de apoyo); las
  tarjetas de tienda ya no usan imágenes generadas.

## Por qué

Una tarjeta de tienda oficial debe mostrar la marca de la tienda, no una imagen inventada con su
nombre. Los sitios de ambas tiendas ya publican logo y banners, así que el prototipo se acerca a
lo que mostraría el Shop con los materiales del seller. Las sombras cortadas hacían que las tarjetas
se vieran planas y recortadas, y la tarjeta de apoyo debía verse igual que la del nivel 1.
