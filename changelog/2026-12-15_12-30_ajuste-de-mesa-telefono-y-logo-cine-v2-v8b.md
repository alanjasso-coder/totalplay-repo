# Ajuste de la mesa, el teléfono de la mano y el logo del cierre (cine v2 · v8b)

**Fecha:** 2026-12-15 12:30
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan revisó la v8 y mandó 8 capturas más: la mesa se veía mal a 35–37 s, la imagen «se iba» a 37–38 s y a 58–59 s, la landing del teléfono de la mano no cubría todo el aparato (franja crema al inicio, huecos blancos al hacer zoom) y el logo final era chico. Además dijo que no había una v8 con audio y efectos. Se rehízo como **v8b**:

- **Teléfono de la mesa.** La máscara de la v8 dejaba la textura 25 px adentro y torcida; ahora usa luminosidad (Lab) y encaja con la cara real a 35–38.9 s.
- **La imagen se queda hasta que el dispositivo sale del cuadro.** Los desvanecimientos eran anteriores a la salida: tableta grande y teléfono de la mesa hasta 39.15–39.35 s, laptop B4 hasta 59.46–59.58 s (los cuadriláteros se prolongaron con extrapolación lineal).
- **Teléfono de la mano.** Se ajustó con una máscara de la cara iluminada (luminosidad alta y croma bajo, que deja fuera los dedos): 0 % de la cara fuera del cuadrilátero en los 104 cuadros (antes ~1 %, hasta 23 px a 64.3 s y 9 % al inicio). La textura entra desde el cuadro de 60.0 s, cuando el teléfono gira de canto (antes se veía la cara cruda).
- **Logo del cierre** de 86 a 190 px de alto, con rebote, resplandor dorado y reflejo; el título se va con el fundido y el logo es lo último que se apaga (119.97 s).
- **Mezcla propia de la v8b.** La «v8» anterior solo llevaba la mezcla de la v6 y sus efectos no seguían a los textos nuevos. Ahora los efectos siguen +170,000, +32,000, la fusión en +200,000, la frase de Plazos fijos y el logo. Música A, −14.0 LUFS.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/armar_quads_v8b.py`, `cine-v2/fuente/mezclar_v8.py`, `cine-v2/graficos/cine_v2_graficos_faseB_v8b_1080p.mp4` (sin audio), `cine-v2/mezcla/cine_v2_mezcla_completo_v8b_A.wav`, `cine-v2/mezcla/cine_v2_v8b_completo_A_1080p.mp4` (con audio, **el entregable**), `cine-v2/efectos/cine_v2_efectos_v8b_A.wav` y `cine_v2_efectos_tabla_v8b.json`, respaldos `fuente/armar_quads_v8_primera.py`, `fuente/componer_pantallas_v8_primera.py`, `fuente/efectos_cine_v2_v6_respaldo.py` y `video-corto-40s/fuente/cine_v2_v8_respaldo.html`.
- Modificados: `cine-v2/fuente/armar_quads_v8.py` (modo `L` para el teléfono de la mesa), `cine-v2/fuente/componer_pantallas_v8.py` (desvanecimientos, extensión de cuadriláteros, escala del teléfono, rango de cuadros en el modo `video`), `cine-v2/fuente/quads_cine_v2_v8.json`, `cine-v2/fuente/efectos_cine_v2.py` (eventos de pedidos, plazos fijos, afiliación y logo), `video-corto-40s/fuente/cine_v2.html` (escena 12), `cine-v2/Gráficos (15 dic).md` (secciones v8b y «Verificado y no verificado (v8b)»), `cine-v2/Efectos (15 dic).md` y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8 anterior y todas las versiones previas de los gráficos, voces, música, el corte base y las mezclas v5–v6.

## Por qué
Con la mesa y el teléfono mal acoplados se pierde la credibilidad ante los líderes: el video vende que el Shop se ve igual en todos los dispositivos. El logo es lo último que se ve y es lo que Alan quiere que se recuerde.

## Sin verificar
No se ha visto en movimiento ni escuchado. Revisado en hojas de contacto del archivo final (mesa 35.0–39.4 s, 58.6–60.6 s, 60.5–64.5 s, cierre 116.8–120 s) y en los cuadros 1438–1446. Entre 38.9 y 39.3 s el teléfono de la mesa sale del cuadro más rápido que la extrapolación (la textura va ~45 px por detrás y ya casi no se ve). Los márgenes blancos de la página móvil a 63.7–64.1 s son contenido de la página, no un hueco. Siguen abiertas con negocio la definición de «créditos activados», la base del +40 % y 200 mil frente a 202 mil pedidos; la voz `12a` sigue pendiente de regenerar; no hay 4K.
