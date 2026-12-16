"""Mezcla la voz en off (VO_F_*) sobre una cama de música + efectos ya normalizada.

Uso:  python mezcla_voz.py <carpeta_tomas> <cama.wav> <salida.wav> [prefijo=VO_F]

- Cada línea se recorta del silencio de sus extremos y su primera sílaba se coloca en la hora de la tabla LINEAS.
- Cadena de la voz: pasa-altos 90 Hz, EQ de presencia (+2 dB a 3 kHz), compresión suave, nivelado por línea,
  un poco de reverb corta (11 %), picos a −6 dBFS.
- Ducking de la cama: −8 dB y un hueco de medios (−4 dB a 1.8 kHz, −2 dB a 350 Hz) bajo cada línea; cada línea sube lo que falte para quedar a ≥ 6 dB sobre la cama (pico ≤ −3 dBFS) (DUCK_DB) (entra 0.12 s antes, sale en 0.35 s), pero la salida se acorta para
  que la cama vuelva a plena potencia justo antes de los golpes de 3.0, 9.0 y 54.0 s, que se respetan.
- Salida: −14 LUFS integrados, pico real ≤ −1.5 dBFS (limitador), 48 kHz estéreo, 60 s exactos.
"""
import os
import re
import subprocess
import sys
import wave

import numpy as np

SR = 48000
FFMPEG = '/opt/homebrew/bin/ffmpeg'
V3 = bool(os.environ.get('V3'))   # V3=1: línea de tiempo de 66.5 s (ver video.html); sin V3, la de 60 s
DURV = 66.5 if V3 else 60.0
GOLPES = [5.0, 11.0, 60.5] if V3 else [3.0, 9.0, 54.0]
VOZ_RMS = -17.0     # nivel de cada línea antes de mezclar (dBFS RMS)
DUCK_DB = -8.0      # cuánto baja la cama bajo la voz
MARGEN = 6.0        # la voz queda al menos así de arriba de la cama (dB RMS) en cada línea
# (archivo, inicio de la primera sílaba en s, ajuste de nivel en dB)   09 y 10 van sueltas: cada una cae en su rótulo
LINEAS = [
    ('01', 0.70, -3.0),   # susurro íntimo
    ('02', 6.75, 0.0),    # sale un poco antes: debe terminar antes del golpe de 9.0
    ('03', 9.70, 0.0),
    ('04', 14.40, 0.0),
    ('05', 23.30, 0.0),
    ('06', 28.30, 0.0),
    ('07', 44.60, 0.0),
    ('08', 47.70, 0.0),
    ('09', 54.50, 0.0),
    ('10', 56.60, 1.5),   # el punto más alto de energía
]


if V3:   # tiempos de la v3: cada línea sigue a su escena (apertura +2, hasta plazos +2, créditos en adelante +4, socios y cierre +6.5)
    LINEAS = [
        ('01', 2.00, -3.0),   # susurro íntimo, con el título «RESULTADOS 2026»
        ('02', 8.75, 0.0),    # debe terminar antes del golpe de 11.0
        ('03', 11.70, 0.0),
        ('04', 16.40, 0.0),
        ('05', 25.30, 0.0),
        ('06', 30.30, 0.0),   # «para todos»: la toma nueva puede durar hasta ~4 s
        ('07', 51.40, 0.0),   # el total de pedidos aterriza a 51.15; la voz entra tras el golpe y termina antes del corte de 53.5
        ('08', 54.20, 0.0),
        ('09', 61.00, 0.0),
        ('10', 63.10, 1.5),
    ]


if V3 and os.environ.get('V4'):   # ronda 3 (14 dic): línea 06 sin «México» (toma elegida) y voz en la escena de plazos fijos (36.45 s: entra con su subtítulo)
    _t06, _tpf = os.environ.get('V4_06', '06C_b'), os.environ.get('V4_PFA', 'PFA_b')
    LINEAS = [(_t06 if k == '06' else k, t0, db) for k, t0, db in LINEAS]
    if _tpf != 'no':
        LINEAS.append((_tpf, 36.45, 0.0))
    LINEAS.sort(key=lambda z: z[1])


def leer(p):
    w = wave.open(p)
    x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
    return x.reshape(-1, w.getnchannels()), w.getframerate()


def escribir(p, y):
    w = wave.open(p, 'wb')
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    w.close()


def lufs(y):
    y.astype(np.float32).tofile('/tmp/_lufs.f32') if False else None
    p = subprocess.Popen([FFMPEG, '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                          '-af', 'ebur128=peak=true', '-f', 'null', '-'], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.communicate(y.astype(np.float32).tobytes())[1].decode()
    return [float(l.split()[1]) for l in err.splitlines() if l.strip().startswith('I:')][-1]


def linea(ruta):
    """Voz procesada de una línea: mono 48 kHz, sin silencios en los extremos."""
    cmd = [FFMPEG, '-v', 'error', '-i', ruta, '-ar', str(SR), '-ac', '1', '-af',
           'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
           'highpass=f=90,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=0.08:ratio=2.5:attack=8:release=120:makeup=1.5',
           '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(cmd), np.float32)


def reverb_corta(x, rt=0.7):
    n = int(rt * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    ir = rng.standard_normal(n) * np.exp(-t / (rt / 5.5))
    ir[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    ir /= np.sqrt(np.sum(ir ** 2))
    size = 1 << int(np.ceil(np.log2(len(x) + n)))
    return np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: len(x)]


def main(carpeta, cama_wav, salida, pref='VO_F'):
    cama, sr = leer(cama_wav)
    assert sr == SR and len(cama) == int(DURV * SR), (sr, len(cama))
    N = len(cama)
    voz = np.zeros((N, 2), np.float32)
    duck = np.zeros(N, np.float32)
    informe = []
    for k, t0, db in LINEAS:
        x = linea(os.path.join(carpeta, f'{pref}_{k}.wav'))
        rms = np.sqrt(np.mean(x ** 2))
        x = x * (10 ** (VOZ_RMS / 20) / (rms + 1e-9)) * 10 ** (db / 20)   # nivelado por línea a VOZ_RMS dBFS (+ ajuste)
        wet = reverb_corta(x)
        x = x * 0.89 + wet * 0.11
        pico = np.abs(x).max()
        if pico > 10 ** (-6 / 20):
            x = x * (10 ** (-6 / 20) / pico)
        f = int(0.03 * SR)
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        a = int(round(t0 * SR))
        b = min(N, a + len(x))
        voz[a:b, 0] += x[: b - a] * 0.97
        voz[a:b, 1] += x[: b - a] * 1.03
        fin = (a + len(x)) / SR
        informe.append((k, t0, fin, len(x) / SR))
        # envolvente del ducking: sube en 0.12 s, sostiene, baja hasta 0.35 s, sin pisar un golpe
        sube, baja = 0.12, 0.35
        for g in GOLPES:
            if fin - 0.02 <= g < fin + baja:
                baja = max(0.08, g - 0.03 - fin)
        i0, i1, i2, i3 = [int(round(v * SR)) for v in (t0 - sube, t0, fin, fin + baja)]
        seg = np.zeros(N, np.float32)
        seg[max(0, i0):i1] = np.linspace(0, 1, i1 - max(0, i0), endpoint=False) if i0 >= 0 else 1
        seg[i1:i2] = 1
        seg[i2:min(N, i3)] = np.linspace(1, 0, min(N, i3) - i2, endpoint=False)
        duck = np.maximum(duck, seg)
    g = 10 ** (DUCK_DB / 20)
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'equalizer=f=1800:t=q:w=0.7:g=-4,equalizer=f=350:t=q:w=1:g=-2', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    cama_eq = np.frombuffer(p.communicate(cama.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[:N]
    d = duck[:, None]
    bajo = (cama * (1 - d) + cama_eq * d) * (1 - (1 - g) * d)
    # nivel mínimo de la voz sobre la cama: ganancia adicional por línea hasta MARGEN dB (sin pasar de pico −3 dBFS)
    for k, t0, fin, dur in informe:
        a, b = int(t0 * SR), min(N, int(fin * SR))
        rv = np.sqrt(np.mean(voz[a:b] ** 2)); rc = np.sqrt(np.mean(bajo[a:b] ** 2))
        falta = MARGEN - 20 * np.log10(rv / (rc + 1e-9))
        if falta > 0:
            pico = np.abs(voz[a:b]).max()
            falta = min(falta, 20 * np.log10(10 ** (-3 / 20) / (pico + 1e-9)))
            voz[a:b] *= 10 ** (max(falta, 0) / 20)
    y = bajo + voz
    # nivelar a −14 LUFS y proteger picos con limitador
    I = lufs(y)
    y = y * 10 ** ((-14 - I) / 20)
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    out = p.communicate(y.astype(np.float32).tobytes())[0]
    y = np.frombuffer(out, np.float32).reshape(-1, 2)[:N]
    escribir(salida, y)
    print('LÍNEAS (id, inicio, fin, duración, voz sobre la cama en dB RMS):')
    for k, t0, fin, dur in informe:
        a, b = int(t0 * SR), int(fin * SR)
        rv = np.sqrt(np.mean(voz[a:b] ** 2)); rc = np.sqrt(np.mean(bajo[a:b] ** 2))
        print('  %s  %.2f → %.2f  (%.2f s)   voz %+.1f dB sobre la cama' % (k, t0, fin, dur, 20 * np.log10(rv / (rc + 1e-9))))
    print('mezcla final: %.1f LUFS, pico %.1f dBFS' % (lufs(y), 20 * np.log10(np.abs(y).max())))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else 'VO_F')
