# Video de fin de año: borrador con la música MUS_C y la voz femenina

**Fecha:** 2026-12-11 18:45
**Tipo:** Funcionalidad
**Requisitos:** Ninguno

## Qué se hizo
Alan dejó en Descargas las voces (`VO_tomas`, 22 tomas) y la pista `MUS_C_60.mp4`, y pidió usar **la voz de la mujer**
y **MUS_C como música de fondo**. Se copiaron a `paquete-flow-upgrade/entrada/` (`voz/tomas/`, `musica/`).

- **Música** (`video-corto-40s/fuente/musica_c.py`): MUS_C_60 (exportada de Google Vids, 70 s) mide **128.0 BPM**.
  Se estira a 120 BPM con `atempo` para que sus pulsos caigan en la rejilla de 0.5 s del video y se editan tres saltos
  (8 pulsos en la intro, 5 en la sección ligera y 8 en el final) con cruce de potencia constante antes del pulso. El
  punto de cada salto se eligió por similitud espectral. Resultado: acorde de apertura en 3.0 s, groove desde 9.0 s,
  golpe del final en 54.0 s, última nota en 58.5 s. Con los efectos de impacto del `audio_guia.py` (`SFX_ONLY=1`) a −14 dB.
- **Voz** (`fuente/mezcla_voz.py`): 10 líneas de `VO_F_*` recortadas, filtradas, niveladas y colocadas por su primera
  sílaba (09 y 10 sueltas, cada una en su rótulo; la 02 sale 0.15 s antes para no pisar el groove de 9.0). La cama baja
  8 dB y pierde medios bajo cada línea; la voz queda 5–10 dB sobre ella.
- **Salidas** en `video-corto-40s/`: `teaser_v2_C_musC_vozF_1080p.mp4` (vigente) y `teaser_v2_C_musC_sinvoz_1080p.mp4`.
  Mezclas en `fuente/audio/`. Hoja de montaje actualizada.

## Verificado
ffprobe: 60.000 s, 1920×1080, 30 fps. Loudness del archivo final −14.1 LUFS, pico −1.1 dBFS. Rejilla de pulsos:
los golpes de graves de la música editada caen a ≤ 0.01 s de la rejilla de 0.5 s en 10–52 s y a 0.04 s en el final.
Duración hablada de cada línea contra su máximo: todas caben (la 10 mide 1.29 s con máximo 1.3 s).

## Sin verificar
**No pude escuchar nada.** No sé si cada toma dice el texto correcto, cómo suena la voz con la música ni cómo
suenan los tres empalmes y el estirado de 6 %. No se renderizó 4K. Las voces vienen a 24 kHz mono. La voz masculina
(`VO_M_*`) se conserva sin usar. Las líneas 09 y 10 sueltas pueden sonar menos continuas que la toma `VO_F_09-10`
(disponible en `entrada/voz/tomas/`). Falta el visto bueno de Rafa y la aprobación de marca de los logos.
