"""Cine v2 · mezcla de voces: conversación en off de cuatro amigos + voz guía Jori, sobre una línea de tiempo de 120 s.

Uso:  python -I mezcla_voces_cine_v2.py <stem.wav> [<tabla.json>] [<linea_de_tiempo.png>]
      python -I mezcla_voces_cine_v2.py --prueba <stem.wav> <video.mp4> <salida.mp4>   (voz a −16 LUFS pegada al video)

- La tabla LINEAS es la única fuente: cada fila es una toma con la hora de su primera sílaba. `on=False` la quita de la mezcla.
- Cadena de cada toma: recorte de silencios (−50 dB), pasa-altos 90 Hz, +2 dB de presencia a 3 kHz, compresión suave,
  nivelado a RMS −19 dBFS (más el ajuste `db` de la fila), reverb corta (10 %), limitador a −6 dBFS, panorama suave por voz.
- Salida: «stem» estéreo de 48 kHz y 120 s exactos, solo voces (sin música ni efectos), pico ≤ −3 dBFS. La mezcla final con
  música (−14 LUFS) se hace aparte, con ducking bajo estas voces.
- Lo que no se oye aquí: tono, actuación y ritmo de cada toma; eso lo valida Alan escuchando.
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 48000
DUR = 120.0
FFMPEG = '/opt/homebrew/bin/ffmpeg'
AQUI = os.path.dirname(os.path.abspath(__file__))
VOZ = os.path.abspath(os.path.join(AQUI, '..', '..', 'paquete-flow-upgrade', 'entrada', 'voz'))
V2, V1, V4 = VOZ + '/tomas_cine_v2/', VOZ + '/tomas/', VOZ + '/tomas_v4/'
RMS_OBJ = -19.0   # nivel hablado de cada toma antes de mezclar (dBFS RMS); el limitador por toma recorta lo que pase de −6 dBFS
PAN = {'JORI': 0.0, 'M1': -0.18, 'M2': -0.08, 'H1': 0.18, 'H2': 0.08}   # −1 izquierda … +1 derecha

# (id, archivo, inicio de la primera sílaba en s, voz, ajuste dB, recorte (a, b) en s dentro del habla, activa, nota)
LINEAS = [
    # 01 · la posada (rótulo 0.8–6.9)
    ('01_apertura', V1 + 'VO_F_01.wav',          0.70, 'JORI', -3.0, None, True,  'susurro de apertura (de la v4)'),
    ('01a',         V2 + 'CVO_01a_M1.wav',       3.20, 'M1',    0.0, None, True,  ''),
    ('01b',         V2 + 'CVO_01b_M1.wav',       5.20, 'M1',    0.0, None, True,  ''),
    ('01c',         V2 + 'CVO_01c_H1.wav',       0.00, 'H1',    0.0, None, False, 'fuera: no cabe antes del puente P1 (el brindis lo cierra la escena 12)'),
    ('P1',          V2 + 'VO_F_P1_b.wav',        8.45, 'JORI', -2.0, None, True,  'zoom a la copa → tableta (cruza el corte de 10 s)'),
    # 02 · catálogo (rótulo 11.0–17.6)
    ('02a',         V2 + 'CVO_02a_M2.wav',      11.50, 'M2',    0.0, None, True,  ''),
    ('02b',         V2 + 'CVO_02b_H2.wav',      14.10, 'H2',    0.0, None, True,  ''),
    ('P2',          V2 + 'VO_F_P2_b.wav',       16.40, 'JORI',  0.0, None, True,  'giro a los escaparates'),
    # 03 · sellers (rótulo 18.6–25.8)
    ('03a',         V2 + 'CVO_03a_H1.wav',      19.30, 'H1',    0.0, None, True,  ''),
    ('03b',         V2 + 'CVO_03b_M1.wav',      22.60, 'M1',    0.0, None, True,  ''),
    ('P3',          V2 + 'VO_F_P3_b.wav',       25.40, 'JORI',  0.0, None, True,  'zoom a la línea dorada → gráfica'),
    # 04 · crecimiento (rótulo 27.6–33.4)
    ('04a',         V2 + 'CVO_04a_M2.wav',      28.40, 'M2',    0.0, None, True,  ''),
    ('04b',         V2 + 'CVO_04b_H2.wav',      31.80, 'H2',    0.0, None, True,  ''),
    # 05 · experiencias (rótulo 36.0–45.6)
    ('05a',         V2 + 'CVO_05a_H2.wav',      35.40, 'H2',    0.0, None, True,  ''),
    ('05b',         V2 + 'CVO_05b_H2.wav',      37.70, 'H2',    0.0, None, True,  ''),
    ('05c',         V2 + 'CVO_05c_H2_vids.wav', 40.20, 'H2',    0.0, None, True,  'toma de Vids (la de AI Studio salió vacía dos veces)'),
    ('P5',          V2 + 'VO_F_P5_a.wav',       44.20, 'JORI', -2.0, None, True,  'zoom a la interfaz → laptop'),
    # 06 · portal de sellers (rótulo 47.0–61.2)
    ('06a',         V2 + 'CVO_06a_M1.wav',      47.60, 'M1',    0.0, None, True,  ''),
    ('06b',         V2 + 'CVO_06b_M1.wav',      51.10, 'M1',    0.0, None, True,  ''),
    ('P6',          V4 + 'VO_F_06C_b.wav',      60.50, 'JORI',  0.0, None, True,  'giro al sitio público (entra con el teléfono de la mano, 60.4 s)'),
    # 07 · sitio público (rótulo 66.6–71.7)
    ('07a',         V2 + 'CVO_07a_M1.wav',      63.50, 'M1',    0.0, None, True,  ''),
    ('07b',         V2 + 'CVO_07b_M1.wav',      66.20, 'M1',    0.0, None, True,  ''),
    # 08 · plazos fijos (rótulo 73.2–81.6)
    ('08a',         V2 + 'CVO_08a_H1.wav',      73.40, 'H1',    0.0, None, True,  ''),
    ('08b',         V2 + 'CVO_08b_H1.wav',      76.60, 'H1',    0.0, None, True,  ''),
    ('PFA',         V4 + 'VO_F_PFA_b.wav',      79.00, 'JORI',  0.0, None, False, 'fuera: repite 08b («nuevas alternativas para pagar»)'),
    # 09 · créditos (rótulo 82.6–89.6)
    ('09a',         V2 + 'CVO_09a_M2.wav',      82.90, 'M2',    0.0, None, True,  ''),
    ('09b',         V2 + 'CVO_09b_M2_vids.wav', 85.50, 'M2',    0.0, None, False, 'fuera: choca con P9, que cae en el acercamiento al aro (86.2 s)'),
    ('P9',          V2 + 'VO_F_P9_b.wav',       86.40, 'JORI', -2.0, None, True,  'zoom a la pantalla encendida → red de paquetes'),
    # 10 · pedidos (rótulo 90.6–99.3)
    ('10a',         V2 + 'CVO_10a_H1_vids.wav', 91.00, 'H1',    0.0, None, True,  'toma de Vids'),
    ('10b',         V2 + 'CVO_10b_H2_vids.wav', 93.60, 'H2',    0.0, None, True,  'toma de Vids'),
    ('P10',         V1 + 'VO_F_07.wav',         97.50, 'JORI',  0.0, None, True,  'cada pedido, una ilusión que llega (de la v4)'),
    # 11 · socios (rótulo 100.9–108.6)
    ('11a',         V2 + 'CVO_11a_M2_vids.wav', 101.20, 'M2',   0.0, None, True,  'toma de Vids'),
    ('11b',         V2 + 'CVO_11b_H1_vids.wav', 104.70, 'H1',   0.0, None, True,  'toma de Vids'),
    ('P11',         V1 + 'VO_F_08.wav',         108.00, 'JORI', 0.0, None, True,  'giro a la mesa (de la v4); termina antes del brindis'),
    # 12 · el brindis (rótulo 114.0–120). El choque de copas del video cae en 112.0 s y el corte al plano abierto en 116.6 s: el brindis va primero
    ('12a',         V2 + 'CVO_12a_M1_vids.wav', 112.65, 'M1',   0.0, None, True,  'toma de Vids con voz distinta a Cleo: se regenera en AI Studio; va tras el choque de copas'),
    ('12b',         V2 + 'CVO_12b_H2_vids.wav', 115.05, 'H2',   0.0, None, True,  'toma de Vids; cae sobre el corte al plano abierto (116.6 s)'),
    ('12c',         V2 + 'CVO_12c_H1_vids.wav', 110.30, 'H1',   1.5, None, True,  'brindis: termina en 111.9 s, justo antes de que choquen las copas (112.0 s)'),
    ('12d',         V2 + 'CVO_12d_M2_vids.wav', 110.42, 'M2',   1.5, None, True,  'brindis, encima de 12c con 0.12 s de desfase'),
    ('P12',         V1 + 'VO_F_09-10.wav',      118.50, 'JORI', 0.0, (0.0, 1.45), True, 'solo «Vamos por más…»: «en 2027» ya lo dicen el brindis y el rótulo'),
]
# límites de escena (s) y rótulos en pantalla, solo para la línea de tiempo dibujada
ESCENAS = [0, 10, 18, 26, 34, 46, 62, 72, 82, 90, 100, 110, 120]
ROTULOS = [(0.8, 6.9), (11.0, 17.6), (18.6, 25.8), (27.6, 33.4), (36.0, 45.6), (47.0, 61.2), (66.6, 71.7), (73.2, 81.6),
           (82.6, 89.6), (90.6, 99.3), (100.9, 108.6), (114.0, 120.0)]


def linea(ruta, corte=None):
    """Toma procesada: mono 48 kHz, sin silencios en los extremos, filtrada y comprimida."""
    cmd = [FFMPEG, '-v', 'error', '-i', ruta, '-ar', str(SR), '-ac', '1', '-af',
           'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
           'highpass=f=90,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=0.06:ratio=3:attack=6:release=120:makeup=1.5',
           '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.check_output(cmd), np.float32).copy()
    if corte:
        a, b = int(corte[0] * SR), int(corte[1] * SR)
        x = x[a:b]
        f = int(0.09 * SR)
        x[-f:] *= np.linspace(1, 0, f)
    return x


def limitar(x, tope_db=-6.0):
    """Limitador de anticipación por toma: las tomas de TTS traen picos 15–18 dB sobre su nivel medio y, sin esto, el pico decidía el volumen."""
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                          'alimiter=limit=%.4f:attack=4:release=70:level=disabled' % (10 ** (tope_db / 20)), '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    return np.frombuffer(p.communicate(x.astype(np.float32).tobytes())[0], np.float32)[: len(x)].copy()


def reverb_corta(x, rt=0.7):
    n = int(rt * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    ir = rng.standard_normal(n) * np.exp(-t / (rt / 5.5))
    ir[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    ir /= np.sqrt(np.sum(ir ** 2))
    size = 1 << int(np.ceil(np.log2(len(x) + n)))
    return np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: len(x)]


def lufs(y):
    p = subprocess.Popen([FFMPEG, '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                          '-af', 'ebur128=peak=true', '-f', 'null', '-'], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.communicate(y.astype(np.float32).tobytes())[1].decode()
    return [float(l.split()[1]) for l in err.splitlines() if l.strip().startswith('I:')][-1]


def escribir(p, y):
    import wave
    w = wave.open(p, 'wb')
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    w.close()


def dibujar(informe, ruta_png):
    """Línea de tiempo: una fila por voz, escenas y rótulos de fondo. Solo para revisar la colocación."""
    from PIL import Image, ImageDraw, ImageFont
    W, H, ML, FILAS = 2400, 560, 90, ['JORI', 'M1', 'H1', 'M2', 'H2']
    im = Image.new('RGB', (W, H), (18, 12, 16))
    d = ImageDraw.Draw(im)
    try:
        f1 = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 15)
        f2 = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 17)
    except Exception:
        f1 = f2 = ImageFont.load_default()
    px = lambda t: ML + t * (W - ML - 12) / DUR
    for a, b in ROTULOS:
        d.rectangle([px(a), 62, px(b), H - 38], fill=(40, 26, 30))
    for i, s in enumerate(ESCENAS):
        d.line([px(s), 40, px(s), H - 30], fill=(95, 70, 76), width=1)
        if i < len(ESCENAS) - 1:
            d.text((px(s) + 4, 40), '%02d' % (i + 1), fill=(220, 165, 44), font=f2)
    for s in range(0, 121, 10):
        d.text((px(s) - 8, H - 26), str(s), fill=(170, 150, 150), font=f1)
    col = {'JORI': (244, 198, 78), 'M1': (224, 0, 10), 'H1': (36, 201, 169), 'M2': (255, 150, 170), 'H2': (120, 170, 255)}
    fy = {k: 76 + i * 88 for i, k in enumerate(FILAS)}
    for k in FILAS:
        d.text((8, fy[k] + 22), k, fill=col[k], font=f2)
        d.line([ML, fy[k] + 66, W - 12, fy[k] + 66], fill=(50, 36, 40))
    for lid, t0, t1, voz, on in informe:
        y = fy[voz]
        if on:
            d.rounded_rectangle([px(t0), y, px(t1), y + 56], 6, fill=col[voz])
            d.text((px(t0) + 4, y + 18), lid, fill=(10, 6, 8), font=f1)
        else:
            d.rounded_rectangle([px(t0), y, px(max(t1, t0 + 2.0)), y + 56], 6, outline=col[voz], width=1)
    d.text((ML, 8), 'Cine v2 · voces sobre la línea de tiempo (fondo claro = rótulo en pantalla; cajas huecas = tomas fuera de la mezcla)', fill=(240, 235, 235), font=f2)
    im.save(ruta_png)


def main(salida, tabla=None, png=None):
    N = int(DUR * SR)
    y = np.zeros((N, 2), np.float32)
    informe, avisos = [], []
    for lid, ruta, t0, voz, db, corte, on, nota in LINEAS:
        if not on:
            informe.append((lid, t0, t0, voz, False))
            continue
        x = linea(ruta, corte)
        x = x * (10 ** (RMS_OBJ / 20) / (np.sqrt(np.mean(x ** 2)) + 1e-9)) * 10 ** (db / 20)
        x = x * 0.90 + reverb_corta(x) * 0.10
        x = limitar(x)
        f = int(0.03 * SR)
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        th = (PAN[voz] + 1) * np.pi / 4
        gl, gr = np.sqrt(2) * np.cos(th), np.sqrt(2) * np.sin(th)
        a = int(round(t0 * SR))
        b = min(N, a + len(x))
        y[a:b, 0] += x[: b - a] * gl
        y[a:b, 1] += x[: b - a] * gr
        informe.append((lid, t0, t0 + len(x) / SR, voz, True))
    # comprobaciones de colocación
    act = sorted([i for i in informe if i[4]], key=lambda i: i[1])
    for i, j in zip(act, act[1:]):
        sol = i[2] - j[1]
        if sol > 0.01 and {i[0], j[0]} != {'12c', '12d'}:
            avisos.append('se pisan %s (fin %.2f) y %s (inicio %.2f): %.2f s' % (i[0], i[2], j[0], j[1], sol))
    if act[-1][2] > DUR:
        avisos.append('la última toma termina pasado el final (%.2f s)' % act[-1][2])
    pico = np.abs(y).max()
    if pico > 10 ** (-3 / 20):
        y *= 10 ** (-3 / 20) / pico
    escribir(salida, y)
    hablado = sum(i[2] - i[1] for i in act)
    print('LÍNEAS (id, voz, inicio → fin):')
    for lid, t0, t1, voz, on in informe:
        print('  %-12s %-5s %7.2f → %7.2f  %s' % (lid, voz, t0, t1, '' if on else '(fuera de la mezcla)'))
    print('tiempo con voz: %.1f s de %.0f (%.0f %%); %d tomas activas, %d fuera' % (hablado, DUR, 100 * hablado / DUR, len(act), len(informe) - len(act)))
    print('stem: %.1f LUFS integrados, pico %.1f dBFS' % (lufs(y), 20 * np.log10(np.abs(y).max())))
    for a in avisos:
        print('AVISO:', a)
    if tabla:
        json.dump([{'id': i[0], 'voz': i[3], 'inicio': round(i[1], 3), 'fin': round(i[2], 3), 'activa': i[4]} for i in informe],
                  open(tabla, 'w'), indent=1, ensure_ascii=False)
    if png:
        dibujar(informe, png)


def prueba(stem, video, salida, objetivo=-16.0):
    """Versión de revisión: el stem nivelado a −16 LUFS (solo voz) y pegado al video sin recodificar la imagen."""
    import tempfile
    import wave
    w = wave.open(stem)
    x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768
    y = x * 10 ** ((objetivo - lufs(x)) / 20)
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    y = np.frombuffer(p.communicate(y.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[: len(x)]
    tmp = tempfile.mkdtemp() + '/prueba.wav'
    escribir(tmp, y)
    subprocess.check_call([FFMPEG, '-v', 'error', '-y', '-i', video, '-i', tmp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida])
    print('prueba: %.1f LUFS, pico %.1f dBFS → %s' % (lufs(y), 20 * np.log10(np.abs(y).max()), salida))


if __name__ == '__main__':
    if sys.argv[1] == '--prueba':
        prueba(*sys.argv[2:5])
    else:
        main(*sys.argv[1:4])
