# Mockups, portal de sellers y cierre del «cine v2» (v8)

**Fecha:** 2026-12-15 11:30
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan eligió la **música A** y mandó 13 capturas de la v7 con ocho correcciones. Se rehízo la capa de gráficos como **v8** (el corte base, las voces, la música y los efectos no cambian):

- **Tracking de la mesa y del teléfono de la mano.** Los cuadriláteros de la v6 estaban corridos 20–30 px en la tableta, el teléfono y la tableta pequeña, y los del teléfono en la mano no cubrían su pantalla. Ahora se segmenta la pantalla clara cuadro por cuadro y se ajusta una recta a cada lado (`armar_quads_v8.py`). La tableta pequeña sigue con pantalla hasta salir del cuadro.
- **Contenido a la proporción de cada pantalla.** Todos los dispositivos muestran la misma home del Shop (slide «Ninja») y cada uno con su proporción: tableta grande 1.03:1, pequeña 1.33:1, laptop 1.72:1, teléfonos verticales. Capturas de la página pública, solo lectura.
- **Portal de sellers.** Se quitan Catálogo, Pedidos, Facturas y Pagos, que no existen. La laptop muestra la **landing de sellers del Figma con scroll** y el flujo del alta (Crear cuenta → Cuéntanos cómo vendes → Sube tus documentos → Tus documentos están listos); la segunda laptop muestra «Enviamos tus documentos a revisión».
- **Teléfono de la mano.** La pantalla entra desde 60.02 s (ya no se ven los óvalos), cubre el bisel real y los teléfonos verticales llevan muesca.
- **Textos.** Sin la palabra «México» («Abierto para cualquier persona»). Plazos fijos animado letra a letra y palabra a palabra con las tarjetas y la voz. Pedidos: **+170,000 en Shop** y **+32,000 en restaurantes** se juntan en **+200,000 pedidos entregados** (170 mil + 32 mil = 202 mil, mostrado como «+200,000» igual que el guion). Socios: titular cinético y logos que entran en arco con giro y rebote. Cierre: las líneas se disuelven, «¡Vamos por más en 2027!» nace letra a letra y el video se funde a negro entre 118.75 y 120 s.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/armar_quads_v8.py`, `cine-v2/fuente/quads_cine_v2_v8.json`, `cine-v2/fuente/componer_pantallas_v8.py`, `video-corto-40s/fuente/render_dispositivos_v8.mjs`, capturas en `video-corto-40s/fuente/assets/pantallas/` (`landing_sellers_2x.png`, `home_d_ninja.png`, `home_d_largo.png`, `home_d_top.png`, `tableta_cuadrada.png`, `tableta_4x3.png`), `cine-v2/graficos/cine_v2_graficos_faseB_v8_1080p.mp4` y `cine-v2/mezcla/cine_v2_v8_completo_A_1080p.mp4`.
- Modificados: `video-corto-40s/fuente/cine_v2.html` (escenas 06, 07, 08, 10, 11 y 12; respaldo de la v7 en `cine_v2_v7_respaldo.html`), `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8» y tabla de escenas) y `Cine v2 · plan del video (guion largo en plano secuencia).md` (§17).
- Intactos: v2–v7 de los gráficos, voces, música, efectos, mezcla A de la v6 (sirve tal cual: el audio no depende de los gráficos).

## Por qué
Las pantallas no se acoplaban al video y mostraban pantallas del portal que no existen; eso resta credibilidad ante los líderes. La landing y el alta son lo que sí está diseñado y entregado. La métrica de pedidos de Rafa (Shop y restaurantes) faltaba en pantalla.

## Sin verificar
No se ha visto en movimiento ni se ha escuchado la v8. Probado en cuadros sueltos y en hojas de contacto del render completo (34.6–39, 47–59.4, 59.8–68, 72.8–81.2, 90.6–99.4, 100.6–109 y 113.8–120 s). Los efectos de sonido de la escena de pedidos siguen en los tiempos de la v7 y pueden quedar medio segundo desfasados con la cuenta de +170,000 y +32,000. La landing del Figma dice «mercado mexicano» en su texto (se lee apenas a ese tamaño). La segunda laptop de la mesa sigue sin pantalla. Siguen abiertas con negocio la definición de «créditos activados», la base del +40 % y 200 mil frente a 202 mil pedidos.
