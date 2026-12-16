# Rediseño de la tienda de Sportium (store page) · Experiencias › Deportes

**Fecha:** 2026-12-11 10:09
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió rediseñar la tienda de Sportium para que sea llamativa, respete el layout de la plantilla
«Store page [look_and_feel] DESK» (`1191:14293`) y sirva para explicar qué es Sportium, con imágenes y
experiencias coherentes con lo que ofrece. Se rehízo la copia que vive en Navegabilidad
(`MWkhxOKC4UyTPqy5XH61sA`, frame «Sportium» `1179:32799`, tienda `1203:14805`). Antes de empezar se
guardó una versión del archivo: «Antes del rediseño de la store page de Sportium».

El orden de la tienda, de arriba abajo:

1. **Hero** «Tu año en movimiento» con una sola imagen navideña y el botón «Ver paquetes». Los 3
   banners del Shop siguen en el frame, ocultos.
2. **Barra de la tienda** con el logo de Sportium y 5 pestañas: Clases, Inscripciones, Titulares,
   Paquetes y Clubes.
3. **Entrena a tu manera:** 4 tarjetas grandes (Alberca, Gimnasio, Clases, Canchas).
4. **Más de 80 clases y talleres:** 12 mini cards (Natación, Bike, Yoga, Pilates, Box, Zumba, Tenis,
   Squash, Básquet, HIIT, Cross Training, Tai-Chi).
5. **Banner «Inscríbete por $1,400»** con «Exclusivo para clientes Totalplay» y los 3 pasos de la
   tienda real (elige tu paquete, paga inscripción + paquete, Sportium te llama para agendar).
6. **Más que un gimnasio:** mosaico de 7 tiles (Escalada, Danza aérea, Liga de fútbol, Senior Club,
   Action Kids y talleres, Artes marciales, Parkour).
7. **Inscripciones 2026:** las dos tarjetas del Shop y un panel rojo con lo que incluye la inscripción.
8. **Titulares 2026** y **Paquetes 2026:** los mismos productos, precios y orden del Shop. Cada tarjeta
   lleva ahora la imagen que ese producto tiene en el nivel 2, así que ya no se repite la foto.
9. **Un Sportium cerca de ti:** banner rojo y 10 chips con los clubes donde el Shop vende (ver «Validación»).
10. Footer. El frame de la tienda pasó de 2304 a 4294 px de alto.

Todo está hecho con los componentes de la librería (tarjetas, cards de categoría, `product-card`,
barra de tienda, chips) cambiando solo contenido, rellenos y tamaños. Los bloques de la plantilla que
no se usaron (tarjetas de descuento, tarjeta grande con cuadrícula) quedan ocultos, no borrados.
Nada de Gotchamanía en la tienda.

## Archivos modificados

- Figma Navegabilidad: tienda `1203:14805`; notas `1205:15413` (reescritas y movidas debajo de la
  tienda); plantilla de Alan `1191:14293` (movida más abajo, sin tocar su contenido); frame exterior
  `1179:32799` (crece a 10743 px de alto).
- `img_tpshop/experiencias/deportes/tienda/`: las 25 imágenes generadas y `README.md` con su uso.
- `Servicios/sportium_oferta-por-club.md`: oferta por club (nuevo).
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Se usaron créditos de IA de Figma:** 25 imágenes nuevas (hero, banner, 4 áreas, 12 clases y 7 del
  mosaico). Son ilustrativas: sin texto ni logotipos, no son fotos de los clubes.
- **Fuentes del contenido:** sportium.com.mx (misión, clubes, banner «Alberca | Gimnasio | Clases |
  Canchas y más», 94 clases en su catálogo, texto de la inscripción) y la tienda real del Shop
  (`totalplayshop.mx/tienda/6412?por=id`: precios, pasos y «Exclusivo para clientes Totalplay»).
  La cifra de clases se corrigió en la validación (ver abajo).
- **El pendiente de la imagen repetida queda resuelto:** el carrusel «Paquetes 2026» y los otros dos
  carruseles repetían la misma foto del Shop en 14 tarjetas.
- **Verificación:** inventario de imágenes en Figma. La tienda tiene 40 distintas, ninguna repetida;
  comparte con el nivel 2 solo las 14 de los productos (el mismo producto, la misma foto) y nada
  con el nivel 1. Capturas de la tienda completa y de hero, banner e inscripciones. No se revisó el
  prototipo navegando. Nada commiteado.
- **Sin respuesta de Sportium** (ver «Validación»): qué incluye cada gama, si la inscripción sola da
  acceso y cuánto tarda en llamar para agendar. Los chips de clubes son visuales y no filtran.
- **Sigue sin haber ligas** del prototipo (el frame «Sportium» no es una sección).

## Validación posterior (11 dic, ~11:00)

Alan pidió validar qué ofrece cada club y si el panel «¿Qué incluye?» se mantenía. Leí la página de
cada club en sportium.com.mx y las 18 fichas de la tienda en el Shop, y cambié lo que no se sostenía:

- **El Shop vende en 10 clubes, no en 12.** Las 18 fichas ofrecen los mismos 10 (Arboledas, Coapa,
  Coyoacán, Cuautitlán, Del Valle, Lindavista, Lomas Verdes, Martín Carrera, San Ángel y Satélite).
  **Condesa y Mundo E son clubes nuevos que abren en 2027**, con preventa propia. Quité sus chips; el
  banner dice «10 clubes» y avisa que esos dos abren en 2027.
- **«Más de 90 clases» no se sostenía.** La suma de los 10 clubes es 87 y cada club tiene entre 23
  (Martín Carrera) y 67 (Coapa). Ahora dice «Más de 80 clases y talleres», en el hero, la tarjeta
  «Clases» y el título de las mini cards.
- **Subtítulos de las áreas, ahora verificables:** Alberca «Natación en los 10 clubes» (el
  aquaerobics solo está en 3), Gimnasio «Fuerza, Bike y Cross Training» (están en los 10) y Canchas
  «Fútbol, squash y pádel» (el tenis solo está en Coyoacán).
- **Mosaico:** Escalada dice «Disponible en 7 clubes» y Parkour «Disponible en 3 clubes».
- **Panel de la inscripción: se queda, pero con otro texto.** «¿Qué incluye?» mezclaba la definición de
  sportium.com.mx con el pago del Shop, y daba a entender que la inscripción sola da acceso. Ahora es
  «Cómo funciona el pago» y usa solo las condiciones de la ficha del Shop: inscripción + proporcional
  del mes + plan anual en una sola exhibición, promociones válidas al 31 dic 2026, solo para
  suscriptores de Totalplay, y que Sportium llama para agendar (paso 3 del banner real).
- **Tabla por club:** `Servicios/sportium_oferta-por-club.md`.
- **Sin respuesta en ninguna de las dos fuentes:** qué incluye cada gama, si la inscripción sola da
  acceso (sportium.com.mx dice que sí; el Shop cobra además el plan) y cuánto tarda Sportium en llamar.
- Lindavista y Martín Carrera dicen «Preventa» en la pestaña del navegador, pero tienen horario y
  calendario y el Shop los vende: los traté como abiertos.
- Sin créditos de IA en esta ronda. Capturas de la tienda completa, el banner y las tarjetas de áreas.

## Por qué

La tienda era la plantilla de Samsung con las fotos del Shop: no explicaba qué es Sportium ni qué se
puede hacer en un club. La plantilla ya traía bloques pensados para eso (tarjetas grandes, mini cards,
mosaico, banner), así que se reordenó para contar la historia de un club (espacios, clases, algo más
que gimnasio, cómo inscribirse, qué paquete, dónde) sin salirse de su layout ni de la librería.
