# Teléfono de la mesa con pantalla apagada y máscara real (cine v2 · v8h)

**Fecha:** 2026-12-15 19:00
**Tipo:** Fix
**Requisitos:** Ninguno

## Qué se hizo
Alan vio la v8f (degradado «encendido» sin interfaz) y dijo que estaba horrible. Se comparó con la pantalla original del clip y con un vidrio apagado en los mismos cuadros; el apagado era el único que se leía como un objeto real. Al ampliarlo apareció la causa de fondo: el cuadrilátero con que se dibujaba la pantalla sobresalía de la pantalla real en 832–844 (la interfaz lo disimulaba). Se corrigió como **v8h** (mismo audio de 125 s):

- **Máscara real en vez de cuadrilátero.** La pantalla del teléfono se mide por color en cada cuadro (relleno por inundación desde el centro, con rango flotante de 5 y tope fijo de 34; se detiene en el bisel), se rellena y se recorta al cuadrilátero dilatado 25 px (4 px desde el cuadro 934). Área de la máscara / cuadrilátero entre 0.85 y 1.10 de 832 a 926; sin fugas de 832 a 936.
- **Vidrio apagado.** Casi negro con un reflejo cálido tenue y una franja diagonal suave, con el desenfoque de profundidad de campo y el grano del clip. Entra en 34.88 s (los cuadros 826–836 tienen fugas bajo la bruma del destello) y sale con el desvanecimiento de la v8d (39.14–39.24 s).
- Descartados: v8f (degradado, parecía pegatina) y v8g (vidrio apagado con el cuadrilátero, desalineado en 832–844).

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v8g.py` (prueba, vidrio apagado con cuadrilátero) y `componer_pantallas_v8h.py` (= v8g + `mascara_pantalla`, `vidrio_apagado`, `dibujar_vidrio`, capa `kind='mask'`), `cine-v2/graficos/cine_v2_graficos_faseB_v8g_1080p.mp4`, `…_v8h_1080p.mp4` y `cine-v2/mezcla/cine_v2_v8g_completo_A_1080p.mp4`, `…_v8h_completo_A_1080p.mp4` (**el entregable es la v8h**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8h») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8f, la v8e, la v8d, la v8c y anteriores, el audio, los textos y el corte base. Solo se rehízo el tramo 750–999 (3 procesos, ~1 min) y se empalmó con los demás tramos de la v8c (`-c copy`).

## Por qué
La pantalla era el último defecto visible del plano y ningún ajuste del cuadrilátero ni de la interfaz lo resolvía; medir la pantalla real garantiza que el vidrio coincida con el teléfono en cada cuadro.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto de la v8h (cuadros 836–940), 9 cuadros de prueba, 8 de entrada/salida y 4 consecutivos (880–883) para ver estabilidad de bordes. Cuadros fuera de 750–999 idénticos a la v8c y costuras 750/1000 sin salto. Hasta el cuadro ~837 el teléfono se ve como en el clip (beige bajo la bruma) y se oscurece en unos 3 cuadros: si se nota, se puede adelantar con otra forma de medir bajo el destello. El borde superior izquierdo de la máscara tiene una irregularidad leve hacia el cuadro 840. El teléfono ya no muestra el Shop (queda como un teléfono apagado); la laptop y la tableta sí. La tableta de la izquierda sigue estirada 1.3× constante (no se tocó). Siguen abiertos los puntos de la v8c: mezcla B, «créditos activados», base del +40 %, 200 mil frente a 202 mil pedidos, voz `12a` y no hay 4K.
