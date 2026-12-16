# Pantalla del teléfono de la mesa sin interfaz (cine v2 · v8f)

**Fecha:** 2026-12-15 18:00
**Tipo:** Fix
**Requisitos:** Ninguno

## Qué se hizo
Alan revisó la v8e y dijo que «no se ajusta para nada» y que el teléfono de la mesa se veía horrible. La v8e había quitado el estiramiento medido, pero a simple vista casi no cambiaba. Se probó y aprobó dejar la pantalla encendida sin interfaz, como **v8f** (mismo audio de 125 s):

- **Causa de fondo.** El teléfono del clip base está generado por IA y no es un rectángulo rígido: sus bordes se apartan de un rectángulo entre 6° y 16° según el cuadro (la laptop, 0.002). Una interfaz con líneas rectas delata cualquier torcedura, y más ajustes de posición, proporción o desenfoque no la quitan.
- **Arreglo.** La pantalla del teléfono de la mesa lleva un degradado liso del morado oscuro del Shop al rojo (con un brillo suave y algo más cálido abajo), la muesca, el vidrio, el desenfoque y la salida de la v8d y más resplandor sobre el soporte y la mesa. La laptop y la tableta siguen mostrando el Shop.
- **Descartado al probar:** la página real muy desenfocada (mancha con pastilla cian) y un degradado con franja clara (parecía una bandera).

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v8f.py` (= v8e + `pantalla_encendida`, `gl` por capa), `cine-v2/graficos/cine_v2_graficos_faseB_v8f_1080p.mp4` (125 s, sin audio) y `cine-v2/mezcla/cine_v2_v8f_completo_A_1080p.mp4` (con audio, **el entregable**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8f») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8e, la v8d, la v8c y anteriores, el audio, los textos y el corte base. Solo se rehízo el tramo 750–999 (3 procesos, ~1 min) y se empalmó con los demás tramos de la v8c (`-c copy`).

## Por qué
Era el último defecto visible del plano y ningún ajuste de la interfaz lo resolvía: sin interfaz no hay nada que se vea torcido.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en 5 cuadros de prueba y en una hoja de contacto de la v8f (cuadros 836–944). Cuadros fuera de 750–999 idénticos a la v8c y costuras 750/1000 sin salto. El teléfono de la mesa ya no muestra el Shop (queda como un teléfono con pantalla encendida de color); si se prefiere mostrar algo, la alternativa es la imagen del banner sin cabecera, con el riesgo de que siga viéndose torcida. El resplandor sobre la mesa apenas se aprecia. La tableta de la izquierda sigue estirada 1.3× de forma constante (no se tocó). Siguen abiertos los puntos de la v8c: mezcla B, «créditos activados», base del +40 %, 200 mil frente a 202 mil pedidos, voz `12a` y no hay 4K.
