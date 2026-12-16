# Interfaz del teléfono de la mesa sin estirarse (cine v2 · v8e)

**Fecha:** 2026-12-15 17:00
**Tipo:** Fix
**Requisitos:** Ninguno

## Qué se hizo
Alan revisó la v8d y mandó dos capturas más (cuadros ~885 y ~910): la interfaz del teléfono de la mesa «se sigue deformando muchísimo» y solo pasaba con ese dispositivo. Se corrigió como **v8e** (mismo audio de 125 s):

- **Causa (medida).** La página móvil se pegaba recortada a una proporción fija de 0.883:1 (la que tenía la pantalla en el cuadro ~845). Ese teléfono está reclinado y la cámara lo recorre, así que su proporción aparente baja de ~0.91 (cuadro 852) a ~0.55 (cuadro 942). Con el recorte fijo, la relación vertical/horizontal de la interfaz pasaba de 0.97 a 1.62 (×1.67) y el ángulo entre sus ejes de 77° a 56°. En la laptop esa relación queda en 0.99–1.00 y 90° y en la tableta en 1.27–1.31, por eso solo se notaba en el teléfono. En la v8d arreglé posición y desenfoque pero no medí la forma del contenido.
- **Arreglo.** La ventana de la página (desde arriba, de ancho completo) toma en cada cuadro la proporción aparente de la pantalla, calculada con las derivadas de la homografía del cuadrilátero en su centro y suavizada (gaussiano de 3 cuadros sobre log ρ). La relación vertical/horizontal del contenido queda en 1.00 durante todo el tramo. El texto conserva su forma; cambia cuánta página se ve (de ~50 % a ~84 % de su alto).
- La inclinación de los bordes, el desenfoque y la salida de la v8d se conservan.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v8e.py` (= v8d + `ar_centro`/`ar_tel`/`tex_telm` y caché del vidrio acotada), `cine-v2/graficos/cine_v2_graficos_faseB_v8e_1080p.mp4` (125 s, sin audio) y `cine-v2/mezcla/cine_v2_v8e_completo_A_1080p.mp4` (con audio, **el entregable**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8e») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8d, la v8c y anteriores, el audio, los textos y el corte base. Solo se rehízo el tramo 750–999 (3 procesos, ~1 min) y se empalmó con los demás tramos de la v8c (`-c copy`).

## Por qué
Una interfaz que se estira al acercarse la cámara delata que no está en el dispositivo; era el último defecto que Alan veía en ese plano.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto de la v8e (cuadros 836–940) y comparaciones con la v8d en 8 cuadros, además de la medición de la relación vertical/horizontal. Cuadros fuera de 750–999 idénticos a la v8c y costuras 750/1000 sin salto. La ventana de la página crece mientras se acerca la cámara, así que el banner «Hasta 50 % OFF En pantallas» aparece hacia el cuadro ~896; si se prefiere que no entren filas nuevas, se puede fijar la ventana en el alto del cuadro 880. La tableta de la izquierda sigue estirada 1.3× de forma constante (no se tocó). La proporción real del teléfono generado no se puede medir (el ajuste por ortogonalidad da entre 0.67 y 0.83 según la focal), por eso se igualó la aparente. Siguen abiertos los puntos de la v8c: mezcla B, «créditos activados», base del +40 %, 200 mil frente a 202 mil pedidos, voz `12a` y no hay 4K.
