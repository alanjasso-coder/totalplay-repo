# Cine v2 · efectos de sonido (15 dic)

76 efectos sintetizados con numpy sobre los 120 s, ya mezclados con las voces y la música A o B. **No se descargó ni se generó nada fuera de esta máquina** (sin Lyria, TTS ni bancos de sonidos): cumple la regla de que nada del negocio sale a Google.

> **Actualización v8c (15 dic, vigente):** el video dura **125 s** y el cierre ya no es seco. La música A termina en 118 s (cae a −42 dB hacia 119.5 s) y no hay voces después de 117 s, así que se rellenan 5 s de silencio y los efectos cubren el cierre: un barrido que acompaña al logo cuando sube al centro (119.15 s), polvo dorado (120.3–123 s), **diez notas de pluck de la pentatónica que siguen el tintineo de las estrellas** (120.8–123.1 s, ascendentes), una subida de luz de 1.25 s, y en 123.0–123.05 s **el último destello**: golpe medio con chispas + brillo con campanas + campana final del logo, que se disuelve con un fundido de coseno de 123.9 a 125 s. 105 eventos (89 hasta la v8b + 16 nuevos), −14.0 LUFS, pico −1.5 dBFS. Mezcla: `mezcla/cine_v2_mezcla_completo_v8c_A.wav`; solos `efectos/cine_v2_efectos_v8c_A.wav`; tabla `efectos/cine_v2_efectos_tabla_v8c.json`; se genera con `fuente/mezclar_v8c.py A`. La mezcla B no se rehízo. Sin escuchar.
>
> **Actualización v8b (15 dic):** los efectos se retemporizaron a los textos de la v8 y hay una mezcla propia con la música A (`mezcla/cine_v2_mezcla_completo_v8b_A.wav`, −14.0 LUFS, pico −1.0 dBFS; solos en `efectos/cine_v2_efectos_v8b_A.wav`, tabla en `efectos/cine_v2_efectos_tabla_v8b.json`, 89 eventos; se genera con `fuente/mezclar_v8.py A`). Cambios: la cifra de pedidos son ahora dos (+170,000 a 91.0–92.7 s y +32,000 a 93.0–94.4 s) que se funden (barrido 95.3, destello 95.85, campana de «+200,000» a 96.1 s); texto de la frase de Plazos fijos a 76.45 s; sub-rótulo «Afiliación» a 49.15 s; logo del cierre a 118.0 s con su reflejo a 118.9 s. Sin escuchar todavía. La versión B de la música no se rehízo para la v8b (Alan eligió la A).

## Qué hay

| Archivo | Qué es |
|---|---|
| `mezcla/cine_v2_v5_completo_A_1080p.mp4` | Gráficos v5 + voces + música A (mi menor) + efectos. 120.000 s, 2880 cuadros, AAC 256 k, −14.0 LUFS, pico −1.5 dBFS |
| `mezcla/cine_v2_v5_completo_B_1080p.mp4` | Lo mismo con la música B (re mayor) |
| `mezcla/cine_v2_mezcla_completo_A.wav`, `..._B.wav` | El audio de cada una, sin video |
| `efectos/cine_v2_efectos_A.wav`, `..._B.wav` | Solo los efectos de cada versión (normalizados a 0.89; para oírlos solos o llevarlos a otra mezcla) |
| `efectos/cine_v2_efectos_tabla.json` | Los 76 eventos: tipo, tiempo, nivel relativo, motivo |
| `efectos/cine_v2_efectos_linea_de_tiempo.png` | Eventos sobre las voces y la rejilla de golpes |
| `fuente/efectos_cine_v2.py` | Generador y mezcla final (`EVENTOS` es la tabla que se edita) |

Las mezclas sin efectos (`cine_v2_v5_voces_musicaA/B_1080p.mp4`) se regeneraron con las voces del brindis ya movidas.

## De dónde salen los tiempos

No se pusieron «a ojo»: se midió el corte base (`corte-base/cine_v2_corte_base_720p.mp4`, luminosidad, diferencia entre cuadros y flujo óptico por cuadro) y se tomaron además los tiempos del dibujo de gráficos (`cine_v2.html`: cada cifra, rótulo y logo). De ahí salen:

- **Destellos y cortes** (9.1, 18.8, 25.2, 32.1, 34.0, 42.0, 58.7, 65.6, 66.3, 72.0, 79.5, 88.4, 88.8, 98.3, 99.0, 109.0, 116.6 s): un golpe, grande, medio o suave según qué tan brillante o brusco sea.
- **Empujes y retrocesos de cámara** (por ejemplo 23.9–25.2, 58.1–59.5, 66.3–67.1, 77.4–79.4, 86.7–88.8, 96.4–98.6 s): un riser que sube hasta el golpe si la cámara empuja, un barrido que baja si retrocede.
- **Cifras** (11.0, 18.6, 27.6, 82.6, 90.6 s): un aire suave al entrar, tics que cuentan de t+0.2 a t+1.7 s siguiendo la curva del contador (frenan al llegar) y una campana al rebote del número.
- **Rótulos y logos** (0.8, 36.0, 47.0, 49.0, 52.4, 67.3, 73.2, 100.9, 114.0 s; los seis logos de socios de 101.6 a 103.35 s; «¡VAMOS POR MÁS EN 2027!» a 117.2 s; logo del Shop a 118.0 s): una nota pulsada suave; los logos suben por la pentatónica; el cierre es un arpegio y una campana larga.
- **Brindis** (112.15, 112.55, 113.45, 114.15, 114.8 s): choques de copa de cristal de 2–3 copas con alturas distintas, y chispas a 114.8 s.

## Los cuatro golpes de la rejilla

| s | Qué se oye | A | B |
|---|---|---|---|
| 34.0 | riser de 3 s desde 31.0 y golpe grande con chispas | cae sobre la entrada del tutti | cae sobre un golpe natural |
| 72.0 | riser de 2 s y golpe grande | refuerza la entrada tras el silencio | cae sobre un golpe natural |
| 98.3 y 100.0 | riser sobre las monedas y estallido a 98.3 s, destello pleno a 99.0 s con polvo, y golpe grande a 100.0 s con barrido a la sala | **llena la parada** (la música cae ahí) | acompaña la subida |
| 110.0 | riser desde 107.2 s, barrido por el cruce a la fiesta y golpe grande | refuerza la subida | cae sobre el hueco que deja la música antes de su pico |

## Cómo suenan

- **Golpes:** sub que cae y termina en la tónica de la música (mi o re), cuerpo grave, crujido agudo y cola de ruido; los medianos y grandes llevan una campana larga en tónica y quinta por la reverb.
- **Risers:** tono que sube de la tónica a cuatro octavas, más un ruido que va del grave al agudo, con trémolo que se acelera.
- **Campanas, tics, plucks y chispas** están **afinados a la tonalidad de la música**, estimada de su cromagrama: A en **mi menor**, B en **re mayor**. Por eso hay un juego de efectos por versión.
- Todo lo que lleva cola pasa por una reverb común de 2.6 s.

## Cómo se fija el nivel

- Cada efecto se fija **relativo a la música que suena en ese instante** (ya con el ducking de las voces), con un piso de −27 dBFS para que sobre una parada no salga demasiado bajo.
- **Cede ante las voces:** −4 dB el ambiente y −5 dB los golpes sin sus graves mientras habla alguien, y **ninguno pasa de la voz** que suena en su ventana (golpe grande: voz +0.5 dB antes de la cesión; el resto: voz −2.5 dB).
- Niveles medidos sobre las señales reales antes del limitador (golpes grandes, efecto contra la cama de música): 34 s +0.1 dB (A) y +0.7 dB (B); 72 s +1.7 dB (los dos); 100 s +5.1 dB (A, la cama está casi callada) y +2.1 dB (B); 110 s +2.0 dB (A) y +1.0 dB (B). Los destellos medianos van de −2 a +12 dB sobre la cama (los más altos, 25.2 s y 65.6 s, caen donde la música ya está bajada por una voz o por un pasaje callado) y donde hay voz quedan al menos 3.6 dB por debajo de ella (ventana de 0.5 s; el nivel de un golpe lo da sobre todo su sub, que no cede ante la voz y no tapa el habla).
- **Limitador:** cae como máximo 0.4 dB en los golpes y como máximo 3.3 dB (A) y 3.4 dB (B) en un solo punto, en 7.2 s, donde habla la voz de la apertura (no es de los efectos); solo 6 y 13 ventanas de 0.1 s de 2398 bajan más de 1.5 dB.

## Verificado y no verificado

- **Verificado:** las dos mezclas duran 120.000 s con 2880 cuadros h264 y AAC estéreo de 48 kHz; −14.0 LUFS y pico −1.5 dBFS; efectos medidos contra la cama y la voz en cada evento; línea de tiempo revisada contra las voces y la rejilla.
- **No verificado: nada se ha escuchado.** Las alturas se estimaron de un cromagrama (puede errar de tonalidad: A se leyó con correlación 0.89 y B con 0.94), el sonido de los golpes y de las copas es sintético y puede sentirse «de librería», y falta ver si los efectos se sienten encima de la música o dentro de ella.

## Qué debe oír Alan

1. **Los cuatro golpes** (34, 72, 100 y 110 s) en A y en B. En A, el de 100 s debe llenar la parada; en B, no pelearse con la subida.
2. **El brindis (110–116 s):** que el «¡Salud!» de 12c/12d, el choque de 112.15 s y los tintineos siguientes se sientan una sola acción, y que el arpegio de 117.2 s y la campana de 118.0 s no pisen la última frase de 12b.
3. **Los contadores:** si los tics que cuentan se sienten finos o molestan bajo las voces (están a −15 dB de la música).
4. **Los barridos de retroceso** (17–19, 25.3, 66.2, 80, 100 s) y el hundimiento de 58–59 s: si suenan a «película» o de más.
5. **Qué sobra:** cualquier efecto que distraiga se apaga quitando su fila de `EVENTOS` o bajando su `rel` (dB relativo a la música) y volviendo a correr:

```bash
python3 -I fuente/efectos_cine_v2.py mezclar musica/MUS_CV2_A_120s.wav voces/cine_v2_voces_stem.wav voces/cine_v2_voces_tabla.json mezcla/cine_v2_mezcla_completo_A.wav graficos/cine_v2_graficos_faseB_v5_1080p.mp4 mezcla/cine_v2_v5_completo_A_1080p.mp4 efectos/cine_v2_efectos_A.wav
```

## Pendiente de aquí en adelante

- **Elegir A o B** (con efectos puede cambiar la decisión: A llena su parada con el efecto, B ya sube).
- **Mezcla final** con la versión elegida y los ajustes de Alan (volumen de la música, efectos que sobran, voz sobre golpes).
- Regenerar `12a` con Cleo (después de las 2:00 del 15 dic, `PARTE_J`) y volver a correr voces, música y efectos.
- Tramos a 1080p reales y 4K; arreglar los artefactos de la piñata y el aro; clip C14 opcional.
- Siguen abiertas las cifras del negocio: definición de «créditos activados», base del +40 % y 200 mil contra 202 mil pedidos.
