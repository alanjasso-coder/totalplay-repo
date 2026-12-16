# Cine v2 · revisión del piloto del bloque A

**Fecha:** 2026-12-14 · **Archivos:** `cine-v2/piloto-A/` (copias de Descargas) · **Hoja de contacto:** `hoja_de_contacto_A4_1fps.png`
**Cómo se revisó:** cuadros de `CV2_A4_250e11b3.mp4` (la secuencia completa de 32 s, 1280×720, 24 fps) a 1 cuadro por segundo y a 4 por segundo alrededor de cada empalme (7–9 s, 15–17 s, 23–25 s). **No se vio en movimiento ni se escuchó nada.**

## Qué es cada archivo
| Archivo | Contenido | Nota |
|---|---|---|
| `CV2_A1.mp4` | A1, primer intento (8 s) | descartado por la extensión |
| `CV2_A1_965d90d3.mp4` | A1, reintento (8 s) | **es el A1 de la cadena** |
| `CV2_A2_32ad72eb.mp4` | A1 + A2 (16 s) | acumulado |
| `CV2_A3_f1fb700d.mp4` | A1 + A2 + A3 (24 s) | acumulado |
| `CV2_A4_250e11b3.mp4` | A1 a A4 (32 s) | **secuencia completa; el archivo que se usa** |

## Veredicto
El piloto **sí funciona como plano secuencia**, con dos empalmes que arreglar. El look es muy cinematográfico y no hay texto legible en ningún cuadro revisado.

| Empalme | Qué se ve | Veredicto |
|---|---|---|
| A1 → A2 (≈ 7.5–8.0 s) | La copa llena el cuadro y se **funde** (≈ 0.75 s de sobreimpresión) con la mujer de la tablet. | Se nota como fundido, no como cámara continua. Se oculta en el montaje con destello dorado y golpe de música, o se reintenta. |
| A2 → A3 (≈ 15–17 s) | La cámara empuja hacia el escaparate y entra por la puerta, sin salto. | **Excelente.** Es el movimiento que se busca. |
| A3 → A4 (24.0 s) | La línea dorada llena el cuadro (≈ 21–23.9 s) y en el cuadro 24.0 **reaparece el escaparate entre los regalos** (repite el final de A2). Una línea dorada lo cruza y se abre la gráfica. | **Salto duro y contenido repetido (≈ 1 s).** Hay que reintentar A4 o taparlo con un fundido dorado. |

## Lo que salió bien
- A1: cuatro personas con rostros naturales, brindis con copas de vino espumoso, burbujas y bokeh dorado; manos bien.
- A2: tablet que emite productos genéricos (audífonos, tenis, suéter, cajas) sin logos ni letras; el escaparate llena el cuadro.
- A3: el escaparate de madera roja con tienda iluminada, red de escaparates conectados por hilos dorados. Muy atractivo.
- A4: pantalla grande con curva dorada y barras sin números ni ejes, público aplaudiendo, destello final que llena el cuadro (sirve de corte oculto al bloque B).

## Lo que no salió como se pidió
1. **Salto en 24.0 s** (arriba).
2. **Fundido en ≈ 8 s** (arriba).
3. **La personaje cambia entre A1 y A2:** en A1 la mujer del suéter rojo tiene cabello largo y ondulado; en A2 la que sostiene la tablet tiene cabello rizado con suéter rojo (mezcla de dos personajes).
4. **Fuera de la paleta:** la piñata de A1 es arcoíris (y su silueta se parece a una «M»); la mesa es rústica de madera, en exterior nocturno con humo, no la mesa elegante carmesí del encargo. Las escenas A2–A4 sí quedan en rojo y dorado.
5. **El público de A4** no son los cuatro amigos y sus caras salen más nítidas de lo pedido (no es grave, pero no repite el reparto).
6. **Línea dorada de A3** parece un tubo de vidrio, no un hilo de luz (efecto raro pero bonito).

## Lo aprendido para los siguientes bloques
- **Extend funciona** (3 a 10 s extra, 24 créditos por 8 s) y entrega un archivo acumulado; para el montaje se usa solo el último. Es el plan 1 del encadenado y sirve para todo el video.
- Frames permite fijar Start y End; es la herramienta para los empalmes que fallen (por ejemplo A1 → A2: poner como End de A1 el cuadro de la copa y como Start de A2 el mismo cuadro).
- **El modelo que Flow asigna a Extend vuelve a «presentar» la escena** en vez de continuar. En los prompts de continuación hay que abrir describiendo el último cuadro («starting exactly on the close-up of …»).
- **Resolución:** descargado en 720p. **1080p Upscaled** estaba disponible sin costo visible; 4K Upscaled pide Upgrade (no se toca).
- **Costos de esta cuenta:** Veo 3.1 Lite 10 créditos por 8 s; Omni 1.2 Flash 24 por 8 s (60 por 15 s). El piloto gastó 164 créditos (920 → 756) con un reintento por tramo, unos **41 por tramo**. Faltan unos 11 tramos de 8 s: **≈ 450 a 500 créditos** estimados con un reintento cada uno; hay 756. Alcanza, sin mucho margen. No se pide más saldo.
- Veo Fast y Quality no aparecieron en el selector.
- Los clips traen audio AAC; se ignora en el montaje.

## Siguiente paso recomendado
1. Aceptar el piloto y seguir con B, C y D con Extend (prompts nuevos que abren describiendo el último cuadro).
2. Corregir A4 con un reintento (24 créditos) y, si se puede, A1 → A2 con Frames (Start/End); si no, tapar los dos empalmes en el montaje con destello dorado, desenfoque de movimiento y golpe de música.
3. Pedir las 4 piezas finales en **1080p Upscaled** al terminar cada bloque.
