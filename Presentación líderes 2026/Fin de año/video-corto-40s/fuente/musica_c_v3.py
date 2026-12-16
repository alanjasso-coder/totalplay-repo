"""Edita MUS_C_60.mp4 (pista de fondo elegida; 128.0 BPM) a 66.5 s sobre el mapa de la v3 (120 BPM).

Uso:  python musica_c_v3.py <MUS_C_60.mp4> <sfx66.wav> <salida_cama.wav> [carpeta_trabajo]

Misma pista y mismo método que musica_c.py (v2, 60 s: ver ahí el mapa de pulsos), con estos cambios de mapa:
  - apertura de 5 s: el acorde de apertura (pulso 4) cae en 5.0 s, en el corte a catálogo; la pista entra en 2.88 s (antes: solo efectos);
    la intro salta 8 pulsos (k = 8, 12 o 16) y el groove (pulso 24) entra en 11.0 s, con la escena de sellers;
  - plazos fijos de 6 s: el groove A dura 2 s más -> repite 1 compás (4 pulsos) dentro del groove A (punto elegido por similitud espectral);
  - entregas de 7.5 s: la sección ligera (pulsos 85-103, 9.5 s) entra completa, sin saltos: 43.5 -> 53.0 s; groove B en 53.0 s;
  - golpe final (pulso 119) en 60.5 s; salta 8 pulsos en el final (k = 124 o 128); última nota en 65.0 s, cola hasta 66.5 s.
Mapa de salida: entra la pista 2.88 · acorde 5.0 · groove 11.0 · ligera 43.5-53.0 · groove B 53.0 · bajo cae 58.5-60.5 · golpe final 60.5 · última nota 65.0.
"""
import os
import subprocess
import sys
import wave

import numpy as np

SR = 48000
FF = '/opt/homebrew/bin/ffmpeg'
FASE = 0.1195                    # tiempo (s) del pulso k=0 en la pista estirada


def tb(k):
    return FASE + 0.5 * k


def leer_wav(p):
    w = wave.open(p)
    x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
    return x.reshape(-1, w.getnchannels())


def escribir_wav(p, y):
    w = wave.open(p, 'wb')
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    w.close()


def lufs(y):
    p = subprocess.Popen([FF, '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                          '-af', 'ebur128=peak=true', '-f', 'null', '-'], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.communicate(y.astype(np.float32).tobytes())[1].decode()
    return [float(l.split()[1]) for l in err.splitlines() if l.strip().startswith('I:')][-1]


def bandas(x, t0, t1):
    """Espectro logarítmico en 20 bandas (60 Hz – 12 kHz) del tramo [t0, t1) de la pista estirada."""
    a, b = int(max(0, t0) * SR), int(t1 * SR)
    seg = x[a:b].mean(1) if b > a else np.zeros(1024)
    seg = np.pad(seg, (0, max(0, 4096 - len(seg))))
    sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    f = np.fft.rfftfreq(len(seg), 1 / SR)
    ed = np.geomspace(60, 12000, 21)
    v = np.array([sp[(f >= ed[i]) & (f < ed[i + 1])].sum() for i in range(20)])
    return 10 * np.log10(v + 1e-12)


def costo(x, c, salto):
    """Qué tan parecido es lo que suena antes y después de saltar 'salto' pulsos desde el pulso c."""
    a, b = tb(c), tb(c + salto)
    d = 0.0
    for (u0, u1) in ((-1.0, 0.0), (0.0, 1.0)):
        d += np.sqrt(np.mean((bandas(x, a + u0, a + u1) - bandas(x, b + u0, b + u1)) ** 2))
    return d


def mejor_corte(x, rango, salto):
    cs = [(costo(x, c, salto), c) for c in rango]
    cs.sort()
    return cs[0][1], cs


def main(mp4, sfx_wav, salida, work='.'):
    os.makedirs(work, exist_ok=True)
    f32 = os.path.join(work, 'S.f32')
    subprocess.check_call([FF, '-v', 'error', '-y', '-i', mp4, '-vn', '-af', 'atempo=0.9375', '-ar', str(SR), '-ac', '2', '-f', 'f32le', f32])
    x = np.fromfile(f32, np.float32).reshape(-1, 2)

    # cortes (siempre en compás: k múltiplo de 4): la intro salta 4 pulsos, el groove A repite 4 pulsos y el final salta 8
    c1, l1 = mejor_corte(x, range(8, 17, 4), 8)
    c2, l2 = mejor_corte(x, range(32, 85, 4), -4)
    c3, l3 = mejor_corte(x, (124, 128), 8)
    print('intro:  corte en pulso %d (salta 8)   costos %s' % (c1, [(c, round(v, 1)) for v, c in l1]))
    print('groove: corte en pulso %d (repite 4)  costos %s' % (c2, [(c, round(v, 1)) for v, c in sorted(l2, key=lambda z: z[1])][:12]))
    print('final:  corte en pulso %d (salta 8)   costos %s' % (c3, [(c, round(v, 1)) for v, c in l3]))

    DURV = 66.5
    N = int(DURV * SR)
    out = np.zeros((N, 2), np.float32)
    t = np.arange(N) / SR

    def tramo(off):                       # pista estirada leída con desplazamiento: S = out + off
        idx = np.round((t + off) * SR).astype(np.int64)
        ok = (idx >= 0) & (idx < len(x))
        y = np.zeros((N, 2), np.float32)
        y[ok] = x[idx[ok]]
        return y

    o1 = tb(4) - 5.0                      # pulso 4 -> 5.0 s
    o2 = o1 + 4.0                         # tras saltar 8 pulsos
    o3 = o2 - 2.0                         # tras repetir 4 pulsos
    o4 = o3 + 4.0                         # tras saltar 8 pulsos
    X = [5.0 + (c1 - 4) * 0.5,            # corte 1 en la salida
         11.0 + (c2 - 24) * 0.5,          # corte 2 (repetición)
         3.0 + (c3 - 4) * 0.5]            # corte 3 (final)
    ramas = [tramo(o1), tramo(o2), tramo(o3), tramo(o4)]
    # ganancia de cada rama: 1 dentro de su tramo, cruce de potencia constante de 0.3 s que TERMINA en el corte
    XF = 0.3
    g = []
    for i in range(4):
        a = np.ones(N, np.float32)
        if i > 0:                         # entra
            u = np.clip((t - (X[i - 1] - XF)) / XF, 0, 1)
            a = np.sin(u * np.pi / 2).astype(np.float32)
        if i < 3:                         # sale
            u = np.clip((t - (X[i] - XF)) / XF, 0, 1)
            a = a * np.cos(u * np.pi / 2).astype(np.float32)
        g.append(a)
    for r, gg in zip(ramas, g):
        out += r * gg[:, None]
    print('cortes en la salida (s): intro %.2f · repetición %.2f · final %.2f' % tuple(X))
    print('acorde 5.0 · groove 11.0 (pulso 24) · ligera 43.5 (pulso 85) · groove B 53.0 (pulso 104) · golpe final 60.5 (pulso 119) · última nota %.2f s' % (5.0 + (136 - 4) * 0.5 - 2.0 - 4.0))

    # fundido de entrada breve (la pista empieza en silencio) y de salida a 60.0 s para que la cola termine en cero
    out *= np.clip(t / 0.05, 0, 1)[:, None]
    out *= np.clip((DURV - t) / 0.7, 0, 1)[:, None]

    sfx = leer_wav(sfx_wav)
    y = out * 0.85 + sfx * 10 ** (-14 / 20)
    I = lufs(y)
    y = y * 10 ** ((-14 - I) / 20)
    p = subprocess.Popen([FF, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    y = np.frombuffer(p.communicate(y.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[:N]
    escribir_wav(salida, y)
    db = [20 * np.log10(np.sqrt(np.mean(y[int(k * SR):int((k + 1) * SR)].mean(1) ** 2)) + 1e-9) for k in range(67)]
    print('dB por segundo:', ' '.join('%.0f' % d for d in db))
    print('cama: %.1f LUFS, pico %.1f dBFS' % (lufs(y), 20 * np.log10(np.abs(y).max())))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else '.')
