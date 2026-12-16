# Salto de la laptop B4, temblor del teléfono y cierre largo (cine v2 · v8c)

**Fecha:** 2026-12-15 14:00
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan revisó la v8b y mandó 6 capturas: la laptop B4 se quedaba sin imagen mientras seguía en cuadro (~59.5–59.9 s) y «se mueve la pantalla»; un «brincoteo» a 58 s; el teléfono de la mano «se mueve horrible, tintinea»; algo parecido en la mesa a 38 s; y pidió un cierre menos abrupto, con el logo de Totalplay Shop, un tintineo y un último destello, aunque el video dure más de 2 minutos. Se rehízo como **v8c** (125 s):

- **Salto de la laptop B4 (58.04 s).** El cuadrilátero tenía un brinco de 34 px en la esquina inferior izquierda entre los cuadros 1393 y 1394. Se prolongó hacia atrás con la trayectoria real de B4 y se mide el borde derecho de la pantalla en el video (perfil de luminancia pantalla → bisel).
- **La imagen se queda hasta que la laptop sale.** Desde 1417 el cuadrilátero se descolgaba del borde hasta 27 px y después se quedaba quieto mientras la laptop salía a ~20 px por cuadro. Ahora lo sigue hasta el cuadro 1437 (59.88 s), con el desvanecimiento de 59.83 a 59.92 s.
- **Temblor.** Medido: los cuadriláteros del teléfono de la mano (mediana 0.7 px por cuadro² a 1080p) y de la laptop principal (0.2 px) ya eran suaves, así que se atendieron dos causas del render: los cambios bruscos de nitidez (mipmaps con salto de nivel, y desenfoque y grano por umbrales; ahora mezcla trilineal y valores continuos) y el tirón al arrancar cada gesto de scroll (la curva empezaba a 3× la velocidad media; ahora arranca a velocidad 0).
- **Cierre de 125 s.** El título se va, el logo sube al centro y crece (190 → 270 px) mientras el plano se desenfoca y oscurece hasta un fondo rojo profundo; 26 destellos de estrella «tintinean» alrededor del logo (120.3–122.9 s); un reflejo dorado recorre las letras; **último destello** a 123.05 s; el logo es lo último que se apaga (124.3–124.95 s) y el video llega a negro en 125 s.
- **Sonido del cierre.** La música A termina en 118 s; se añaden 16 efectos (barrido al subir el logo, polvo dorado, diez notas de pluck que siguen las estrellas, una subida de luz, golpe + brillo + campana final en el destello) y un fundido de coseno de 123.9 a 125 s. Mezcla de 125 s, −14.0 LUFS.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/estabilizar_v8c.py`, `cine-v2/fuente/componer_pantallas_v8c.py`, `cine-v2/fuente/mezclar_v8c.py`, `cine-v2/fuente/quads_cine_v2_v8c.json`, `cine-v2/graficos/v8c/ov/` (capa de textos; la v8 queda aparte), `cine-v2/graficos/cine_v2_graficos_faseB_v8c_1080p.mp4` (125 s, sin audio), `cine-v2/mezcla/cine_v2_mezcla_completo_v8c_A.wav`, `cine-v2/mezcla/cine_v2_v8c_completo_A_1080p.mp4` (con audio, **el entregable**), `cine-v2/efectos/cine_v2_efectos_v8c_A.wav` y `cine_v2_efectos_tabla_v8c.json`, respaldos `cine-v2/fuente/efectos_cine_v2_v8b_respaldo.py` y `video-corto-40s/fuente/cine_v2_v8b_respaldo.html`.
- Modificados: `video-corto-40s/fuente/cine_v2.html` (escena 12: cierre largo), `video-corto-40s/fuente/render_cine_v2.mjs` (duración por variable `DUR`), `cine-v2/fuente/efectos_cine_v2.py` (16 eventos de cierre), `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8c»), `cine-v2/Efectos (15 dic).md` y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8 y la v8b (gráficos y mezclas), el corte base, las voces, la música y las mezclas v5–v7.

## Por qué
El salto de 58 s y la laptop que se queda «vacía» mientras sale del cuadro rompen la ilusión justo donde el video dice que el Shop se ve igual en todos los dispositivos, y el cierre en 1.25 s de fundido a negro le quitaba peso a lo último que se ve: la marca.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto del archivo final y en medidas (aceleración de cuadriláteros, ffprobe, sonoridad). La causa del «tintineo» del teléfono se atribuyó a nitidez y scroll por descarte (los cuadriláteros ya eran suaves); si Alan lo sigue viendo, hay que revisar cuadro a cuadro qué momento exacto es. A 39.1–39.2 s la textura del teléfono de la mesa sigue ~45 px detrás al salir (casi invisible). La mezcla B no se rehízo. Siguen abiertas con negocio «créditos activados», la base del +40 %, 200 mil frente a 202 mil pedidos y la voz `12a`; no hay 4K.
