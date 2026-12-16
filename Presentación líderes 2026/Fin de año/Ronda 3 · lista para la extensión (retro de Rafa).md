# Ronda 3 · qué tienes que hacer con la extensión (Claude en Chrome)

**Fecha:** 2026-12-14. **Video:** `video-corto-40s/teaser_v3b_vozF_1080p.mp4` (66.5 s, ya con los cambios de gráficos y de música).

La extensión solo rehace **una voz y un clip**. Todo lo demás (apertura, plazos fijos, pedidos, música, efectos) ya está
hecho en código y no necesita generar nada.

**Estado (14 dic, tarde):** las 8 voces ya llegaron y están en la v4 (línea 06 = `06C_b`, plazos = `PFA_b`). Falta solo el clip `C14_restaurante` (opcional).

## Lo que tienes que hacer, en orden

| # | Qué | Dónde | Resultado en Descargas |
|---|---|---|---|
| 1 | ~~Buscar el nombre de la voz~~ Ya está: **Jori** (Gemini TTS en AI Studio; la extensión lo confirmó con su historial el 14 dic; «Fola» era la voz de otra demo en Vids). El archivo ya la lleva escrita | — | — |
| 2 | Pegar `paquete-flow-upgrade/pegar/PARTE_E_VOZ_LINEA_06.txt` en Claude en Chrome (cuenta de Alex) | Chrome | 8 tomas: `VO_F_06A_a`, `06A_b`, `06B_a`, `06B_b`, `06C_a`, `06C_b`, `PFA_a`, `PFA_b` |
| 3 | Cuando termine, pegar `paquete-flow-upgrade/pegar/PARTE_F_CLIP_C14_RESTAURANTE.txt` (no lleva voz ni nombre; es autónomo) | Chrome → Flow | 1 clip: `C14_restaurante.mp4` |
| 4 | Pasarme el reporte de cada una (tabla con duración y «cabe: sí/no») y avisarme «ya están en Descargas» | Aquí | — |

Si la extensión te pide pagar, aceptar términos, captcha o verificación, **se detiene y te pregunta**: no lo apruebes por
ella; es decisión tuya o de Alex.

## Qué cambia en el video con cada archivo

| Archivo | Para qué sirve | Si no llega |
|---|---|---|
| `VO_F_06A_*` · «Más que abrir las puertas a todo México… es para todos.» (hasta 4.0 s) | Línea 06 con la frase de Rafa | Se queda la toma vieja |
| `VO_F_06B_*` · «Abrimos las puertas… a todos.» (hasta 2.6 s) | Opción más corta | Ídem |
| `VO_F_06C_*` · «Una tienda abierta para todos.» (hasta 2.4 s) | Opción más corta y directa | Ídem |
| `VO_F_PFA_*` · «Nuevas formas de comprar.» (hasta 1.8 s) | **Opcional.** Voz sobre la escena de plazos fijos (hoy no hay voz entre 33 y 51 s) | La escena queda sin voz, solo con música y campanas |
| `C14_restaurante` | **Opcional, recomendado.** Fondo propio para «+32,000 pedidos en restaurantes»; hoy el video no muestra nada de restaurantes | Se queda C10 (cajas) de fondo |

Entre las tres frases de la línea 06, elegimos **a oído**: yo mido que quepan en su ventana, tú escuchas y decides. Alan dijo que
el mensaje es «abierto a todos», no solo México.

## Lo que hago yo cuando me avises (no tienes que hacer nada más)

1. Copio los archivos a `paquete-flow-upgrade/entrada/` (voces en `voz/tomas/`, clip en `clips/`) y mido duraciones.
2. Mezclo la toma de la línea 06 que elijas (y la de plazos si la quieres) con la misma cadena de la voz.
3. Si llegó C14, lo meto entre C10 y C11 (46–48.5 · 48.0–50.5 · 49.9–53.5) y reviso que no tenga letras ni logos.
4. Reconstruyo 1080p, reviso cuadros y niveles, y te entrego la **v4**. El 4K lo hago al final, cuando ya no haya cambios
   (Anabel todavía no manda su retro).

## Lo que sigue pendiente aparte

- Retro de Anabel (Rafa se lo pasó). Conviene esperarla para hacer un solo render final en 4K.
- «Video chusco» con las caras del área: otro proyecto; esperar a que Rafa mande ejemplos. Necesita fotos de las personas
  y su permiso, y no se suben a la cuenta de Alex.
- Definir con Rafa qué cuenta como «crédito activado» y si el +40 % es en pesos o en unidades.
