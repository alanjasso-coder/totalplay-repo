"""Edita MUS_C_60.mp4 (pista de fondo elegida; 128.0 BPM) a 60 s sobre el mapa del video (120 BPM).

Uso:  python musica_c.py <MUS_C_60.mp4> <sfx60.wav> <salida_cama.wav> [carpeta_trabajo]

1) Estira la pista a 120 BPM (atempo 0.9375): cada pulso cae en un múltiplo de 0.5 s de la salida.
2) Mapa de pulsos de la pista (k = número de pulso; cada pulso estirado dura 0.5 s; tb(k) = 0.1195 + 0.5·k):
     k=4   acorde de apertura        → 3.0 s   (golpe grande del video)
     k=24  entra el groove           → 9.0 s   (fondo de tiendas)
     k=85  empieza la sección ligera (breakdown), k=104 vuelve el groove
     k=119 golpe del final           → 54.0 s
     k=136 última nota, luego cola
3) Tres saltos de compás (con cruce de potencia constante justo ANTES del pulso, para no borrar el golpe):
     saltar 8 pulsos en la intro (k = 8, 12 o 16), 5 en la sección ligera (k≈88–101) y 8 en el final (k = 124 o 128).
   El punto exacto de cada salto se elige por similitud espectral antes y después del corte.
4) Suma la capa de efectos (impactos y aterrizajes de cifras) 14 dB por debajo, normaliza a −14 LUFS y limita picos a −1.5 dBFS.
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

    # cortes: la intro y el final saltan 2 compases enteros (cortes en compás: k múltiplo de 4); la sección ligera salta 5 pulsos
    c1, l1 = mejor_corte(x, range(8, 17, 4), 8)
    c2, l2 = mejor_corte(x, range(88, 102), 5)
    c3, l3 = mejor_corte(x, (124, 128), 8)
    print('intro:  corte en pulso %d (salta 8)   costos %s' % (c1, [(c, round(v, 1)) for v, c in l1]))
    print('ligera: corte en pulso %d (salta 5)   costos %s' % (c2, [(c, round(v, 1)) for v, c in sorted(l2, key=lambda z: z[1])]))
    print('final:  corte en pulso %d (salta 8)   costos %s' % (c3, [(c, round(v, 1)) for v, c in l3]))

    N = 60 * SR
    out = np.zeros((N, 2), np.float32)
    t = np.arange(N) / SR

    def tramo(off):                       # pista estirada leída con desplazamiento: S = out + off
        idx = np.round((t + off) * SR).astype(np.int64)
        ok = (idx >= 0) & (idx < len(x))
        y = np.zeros((N, 2), np.float32)
        y[ok] = x[idx[ok]]
        return y

    o1 = tb(4) - 3.0                      # pulso 4 → 3.0 s
    o2 = o1 + 4.0                         # tras saltar 8 pulsos
    o3 = o2 + 2.5                         # tras saltar 5
    o4 = o3 + 4.0                         # tras saltar 8
    X = [3.0 + (c1 - 4) * 0.5,
         9.0 + (c2 - 24) * 0.5,
         9.0 + (c3 - 24 - 5) * 0.5 - 0.0 + 0.0]
    X[2] = 9.0 + (c3 - 24 - 5) * 0.5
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
    print('cortes en la salida (s): intro %.2f · ligera %.2f · final %.2f' % tuple(X))
    print('golpe de apertura en 3.0 s (pulso 4) · groove desde 9.0 s (pulso 24) · golpe final en 54.0 s (pulso 119) · última nota en %.2f s' % (9.0 + (136 - 29 - 8) * 0.5))

    # fundido de entrada breve (la pista empieza en silencio) y de salida a 60.0 s para que la cola termine en cero
    out *= np.clip(t / 0.05, 0, 1)[:, None]
    out *= np.clip((60.0 - t) / 0.7, 0, 1)[:, None]

    sfx = leer_wav(sfx_wav)
    y = out * 0.85 + sfx * 10 ** (-14 / 20)
    I = lufs(y)
    y = y * 10 ** ((-14 - I) / 20)
    p = subprocess.Popen([FF, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    y = np.frombuffer(p.communicate(y.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[:N]
    escribir_wav(salida, y)
    db = [20 * np.log10(np.sqrt(np.mean(y[int(k * SR):int((k + 1) * SR)].mean(1) ** 2)) + 1e-9) for k in range(60)]
    print('dB por segundo:', ' '.join('%.0f' % d for d in db))
    print('cama: %.1f LUFS, pico %.1f dBFS' % (lufs(y), 20 * np.log10(np.abs(y).max())))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else '.')
