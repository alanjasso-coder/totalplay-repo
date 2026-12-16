# Cine v2 · música editada a la rejilla y mezcla con voces (15 dic)

Resultado en `cine-v2/mezcla/`: **`cine_v2_v5_voces_musicaA_1080p.mp4`** y **`cine_v2_v5_voces_musicaB_1080p.mp4`** (gráficos v5 + voces + música A o B; 120.000 s, H.264 sin recodificar y AAC 256 kb/s, mezcla a −14.0 LUFS y pico real −1.5 dBFS) y los WAV `cine_v2_mezcla_musicaA.wav` / `..._musicaB.wav`. La música sola, ya editada a 120 s, está en `cine-v2/musica/MUS_CV2_A_120s.wav` y `MUS_CV2_B_120s.wav`, con la imagen `..._nivel_por_compas.png` (nivel de cada compás contra los golpes de la rejilla). Sin efectos todavía.

## Qué llegó
`MUSICA_VIDS_CV2.mp4` (se descargó en `~/Downloads`; copiado a `paquete-flow-upgrade/entrada/musica/`, el original sigue en Descargas): un solo archivo de 4:23 que trae **las dos versiones** de la pista larga de Vids (Lyria 3.5) una tras otra: **A = 0–122 s** y **B = 127–251 s** (cinco segundos de silencio en medio), más una pista de subtítulos automática de Vids con dos líneas en hindi sobre sonidos de coro (se ignora). El reporte de la extensión no se pegó: no sé cuántas generaciones ni créditos gastó. Cada versión se cortó a `cine-v2/musica/MUS_VIDS_A.wav` y `MUS_VIDS_B.wav`.

## Qué medí
- **Las dos están a 120.00 BPM exactos** (ajuste por peine de pulsos; compás de 2 s), con la primera pulsación de compás a 0.035 s (A) y 0.635 s (B). No hace falta estirar el tiempo: basta con trabajar por compases enteros.
- Pero **la estructura no cae en la rejilla del video**: los golpes naturales de A están en 36.0 y 66.0 s y la entrada fuerte final en 74 s; los de B, en 24.6, 62.6 y 76.6 s. Es lo que ya se anticipaba (la herramienta no respeta tiempos absolutos).
- Arco de A (nivel por compás): intro baja con pulsos (0–24 s) · tutti (24–42) con hueco de silencio de 1 s a 35 s antes del golpe de 36 · respiro sin bajos (42–56) · subida (56–62) · silencio (64–66) y golpe a 66 · calma (68–74) · empuje (74–100) · parada (100–112, sin bajos) · pico (112–118) · última nota a 118. Tiene más contraste que B.
- Arco de B: intro muy baja (0.6–8.6 s) · groove medio (8.6–24.6) · golpe a 24.6 y tutti creciente (24.6–48) · calma (56.6–62.6) · golpe a 62.6 · calma (70–76) · golpe a 76.6 · medio (76–100) · más fuerte (100.6–110.6) · pico (112.6–118.6) · última nota a 118.6. Más pareja (nivel entre −35 y −12 dB).

## Edición por compases (`cine-v2/fuente/musica_cine_v2.py`)
El compás n de salida empieza en 2·(n−1) s; los golpes de la rejilla son los compases 18 (34 s), 37 (72 s), 51 (100 s), 56 (110 s) y la última nota el 60 (118 s). Se repiten o se saltan compases enteros y cada costura se esconde en un silencio, en una repetición de textura o en un fundido cruzado de 0.5 s; entre los candidatos se eligió el de menor salto espectral medio (dB por banda; entre 3 y 7 dB, no es pequeño: es lo mejor que dieron los candidatos).

**Música A** (7 costuras):
| Salida | Fuente | Qué hace |
|---|---|---|
| 0–22 s | A1–11 | Intro |
| 22–46 s | A7–18 | repite 5 compases de la intro (costura A11→A7, 5.5 dB), sigue con la subida y entra el **tutti en 34 s (A13)**; acaba en el hueco de silencio de A18 |
| 46–58 s | A22–27 | respiro sin bajos (la costura cae en el hueco) |
| 58–72 s | A27–33 | repite un compás del respiro (5.0 dB), sube y llega al silencio de A33 |
| 72–82 s | A38–42 | **entrada fuerte en 72 s (A38)**; la costura A33→A38 cae en el silencio y trae el riser de A37 |
| 82–104 s | A42–52 | repite un compás del empuje (3.2 dB); a **100 s** el empuje cae a la parada (A51) |
| 104–116 s | A54–59 | salta un compás de la parada (5.7 dB), **sube a 110 s con el pico (A57)** |
| 116–120 s | A59–60 | repite un compás del pico (4.0 dB) y **última nota a 118 s** |

**Música B** (2 costuras): salida 0–20 s = B1–10; 20–100 s = B6–45 (repite 5 compases de la intro, 7.2 dB, y salta 5 compases de la parte media, 4.2 dB: los golpes de B caen en 34 y 72 s sin tocarlos y la parte más fuerte empieza en 100 s); 100–120 s = B51–60 tal cual (dip a 110 s, pico desde 112 s y **última nota a 118 s**).

Verificación sin oír: duración 120.000 s en ambas; en cada costura se midió la segunda derivada de la señal (detector de clics): ningún pico pasa del nivel local (×0.1 a ×1.3).

## Mezcla (`musica_cine_v2.py mezclar`)
Música a −22 LUFS antes de mezclar; por cada toma de voz se baja la música lo que haga falta para que la voz quede **al menos 8 dB** sobre la cama (entre −3 y −12 dB, entrada 0.12 s, salida 0.35 s) y se le quita un poco de medios (−4 dB a 1.8 kHz, −2 dB a 350 Hz); **cerca de los golpes (34, 72, 100, 110 s) el ducking no pasa de −2.5 dB** para que se oigan. La voz queda entre +8 y +23 dB sobre la cama (A: mediana ≈ 10 dB; en las partes fuertes llega al mínimo de 8.5 dB). Después, nivelado a −14 LUFS y limitador (pico −1.5 dBFS).

## Qué hay que oír (Alan) — no he oído nada de esto
- **Cuál versión**: A tiene más contraste (respiro, parada, pico) pero 7 costuras; B es más pareja y solo tiene 2. Escuchar primero las dos entradas (34 y 72 s), la parada de A a 100 s y el pico de 110 s.
- **Costuras**: A en 22, 46, 58, 72, 82, 104 y 116 s; B en 20 y 100 s. Si alguna suena a corte, se prueba otro compás candidato (cada una tiene 2–3 alternativas en el informe del script).
- **100 s en A no es un golpe, es una caída a la parada**; el golpe lo pondrán los efectos (impacto + riser). Lo mismo con 110 s en las dos: A sube, B hace un hueco y luego el pico (2 s después).
- **Voz sobre golpes**: `04b` cruza el golpe de 34 s y `P11` termina a 110.2 s, justo en el de 110 s. Si estorban, se mueven 0.3–1 s en `mezcla_voces_cine_v2.py`.
- **Volumen de la música**: queda bajo las voces (hay voz en el 76 % del tiempo). Si se quiere más presencia en los tramos sin voz (68–73 s, 79–83 s), se sube `mus_lufs` (hoy −22) y el ducking baja más.
- **Origen y permisos**: pista generada con Lyria en Vids (cuenta de Alex); el reporte de la extensión no llegó, así que no sé cuántas generaciones se usaron.

## Sigue
Efectos (copas y brindis, destellos, impactos y risers en 34, 72, 100 y 110 s, whooshes de los puentes), mezcla final con la versión elegida y revisión a oído de Alan.

## Actualización 15 dic (efectos)
Las dos mezclas `cine_v2_v5_voces_musicaA/B_1080p.mp4` se regeneraron con las voces del brindis ya movidas (ver `Voces (15 dic).md`, «Ajuste del 15 dic»); los números de ducking de `P11` y de la escena 12 de arriba son los de la primera pasada. La versión con efectos es `cine_v2_v5_completo_A/B_1080p.mp4` (ver `Efectos (15 dic).md`).
