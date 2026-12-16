"""Cine v2 · música: edita por compases las dos versiones de Vids (A y B, 120 BPM) a la rejilla de 120 s y las mezcla con las voces.

Uso:
  python -I musica_cine_v2.py armar  A|B  <salida_musica.wav> [<grafica.png>]
  python -I musica_cine_v2.py mezclar <musica.wav> <voces_stem.wav> <voces_tabla.json> <mezcla.wav> [<video_in.mp4> <video_out.mp4>]

Las dos pistas están a 120.00 BPM (compases de 2 s) con la primera pulsación en FASE s; los golpes de la rejilla del video (34, 72, 100 y 110 s,
última nota a 118 s) son los compases 18, 37, 51, 56 y 60. Se repiten o se saltan compases enteros y las costuras se esconden en silencios,
en repeticiones de textura o en un fundido cruzado de 0.5 s. Cada costura se evalúa (salto medio de bandas, dB) y entre los candidatos
se elige la mejor.
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

SR = 48000
DUR = 120.0
FFMPEG = '/opt/homebrew/bin/ffmpeg'
AQUI = os.path.dirname(os.path.abspath(__file__))
MUS = os.path.abspath(os.path.join(AQUI, '..', 'musica'))
FASE = {'A': 0.035, 'B': 0.635}   # s de la primera pulsación de compás (medido con peine de pulsos)
GOLPES = [34.0, 72.0, 100.0, 110.0]


def cargar(ruta):
    r = subprocess.run([FFMPEG, '-v', 'error', '-i', ruta, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def escribir(p, y):
    w = wave.open(p, 'wb')
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    w.close()


def lufs(y):
    p = subprocess.Popen([FFMPEG, '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                          '-af', 'ebur128=peak=true', '-f', 'null', '-'], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.communicate(y.astype(np.float32).tobytes())[1].decode()
    return [float(l.split()[1]) for l in err.splitlines() if l.strip().startswith('I:')][-1]


def rms_db(y):
    return 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9)


# ── costuras ──────────────────────────────────────────────────────────────────
_BANDAS = np.geomspace(60, 12000, 41)


def espectro(x):
    """Energía por bandas (dB) del tramo mono x."""
    m = x.mean(1) if x.ndim == 2 else x
    n = 1 << int(np.ceil(np.log2(max(len(m), 4096))))
    S = np.abs(np.fft.rfft(m * np.hanning(len(m)), n)) ** 2
    f = np.fft.rfftfreq(n, 1 / SR)
    return np.array([10 * np.log10(S[(f >= a) & (f < b)].sum() + 1e-12) for a, b in zip(_BANDAS[:-1], _BANDAS[1:])])


def costo(src, fase, k_fin, k_ini, ventana=0.5):
    """Salto medio (dB por banda) entre la ventana antes del fin del compás k_fin y la ventana tras el inicio del compás k_ini."""
    fin = int((fase + 2 * k_fin) * SR)
    ini = int((fase + 2 * (k_ini - 1)) * SR)
    w = int(ventana * SR)
    a, b = src[fin - w:fin], src[ini:ini + w]
    if len(a) < w or len(b) < w:
        return 99.0
    return float(np.mean(np.abs(espectro(a) - espectro(b))))


# ── planes de edición (compás de salida n empieza en 2·(n−1) s) ───────────────────
def plan(nombre, src):
    """Devuelve la lista de tramos (compás_inicial_fuente, n_compases, pre, post) y el informe de costuras.
    pre = s de la fuente anteriores al inicio del tramo que se mezclan con la cola del anterior; post = s de continuación del anterior."""
    f = FASE[nombre]
    info = []

    def mejor(cands, k_fin_de, k_ini_de, etiqueta):
        puntos = [(costo(src, f, k_fin_de(c), k_ini_de(c)), c) for c in cands]
        c = min(puntos)[1]
        info.append((etiqueta, c, min(puntos)[0], sorted(puntos)[:3]))
        return c

    if nombre == 'A':
        # 1–17: intro y subida (A1–12 + repetición de 5 compases); 18–23: tutti (A13–18, acaba en el hueco de 35 s); 24–31: respiro (A22–28 + 1);
        # 32–36: subida con el silencio previo al golpe (A29–33); 37–50: empuje (A38–50 + 1); 51–55: parada (A51–56 sin 1); 56–59: pico (A57–59 + 1); 60: final
        e = mejor(range(6, 12), lambda c: c, lambda c: c - 4, 'repetir 5 compases de la intro')
        r = mejor(range(23, 28), lambda c: c, lambda c: c, 'repetir 1 compás del respiro')
        p = mejor(range(40, 49), lambda c: c, lambda c: c, 'repetir 1 compás del empuje')
        s = mejor(range(52, 56), lambda c: c - 1, lambda c: c + 1, 'saltar 1 compás de la parada')
        k = mejor(range(57, 60), lambda c: c, lambda c: c, 'repetir 1 compás del pico')
        T = [(1, e, 0, 0), (e - 4, 5, .25, .25), (e + 1, 12 - e, 0, 0), (13, 6, 0, 0),
             (22, r - 21, .02, .02), (r, 8 - (r - 21), .25, .25),         # A22..r, repetición de r, resto hasta A28
             (29, 5, 0, 0), (38, p - 37, .5, .02), (p, 14 - (p - 37), .25, .25),
             (51, s - 51, 0, 0), (s + 1, 56 - s, .25, .25), (57, k - 56, 0, 0), (k, 4 - (k - 56), .25, .25), (60, 1, 0, 0)]
        return T, info
    # B: 1–17: intro + 5 compases repetidos; 18–36: B13–31 (golpes en 18 y 37); 37–44: B32–39; 45–50: seis compases de B40–50; 51–60 natural
    e = mejor(range(9, 13), lambda c: c, lambda c: c - 4, 'repetir 5 compases de la intro')
    m = mejor(range(39, 46), lambda c: c, lambda c: c + 6, 'saltar 5 compases de la parte media')
    T = [(1, e, 0, 0), (e - 4, 5, .25, .25), (e + 1, 12 - e, 0, 0), (13, 27, 0, 0),
         (40, m - 39, 0, 0), (m + 6, 45 - m, .25, .25), (51, 10, 0, 0)]
    return T, info


def armar(nombre):
    src = cargar(os.path.join(MUS, 'MUS_VIDS_%s.wav' % nombre))
    T, info = plan(nombre, src)
    # fusionar tramos contiguos de la fuente (sin costura)
    M = []
    for k0, n, pre, post in T:
        if n <= 0:
            continue
        if M and M[-1][0] + M[-1][1] == k0:
            M[-1] = (M[-1][0], M[-1][1] + n, M[-1][2], M[-1][3])
        else:
            M.append((k0, n, pre, post))
    total = sum(n for _, n, _, _ in M)
    assert total == 60, (nombre, total, M)
    N = int(DUR * SR)
    out = np.zeros((N + SR, 2), np.float32)
    f = FASE[nombre]
    cum = 0
    for i, (k0, n, pre, post) in enumerate(M):
        a = int(round((f + 2 * (k0 - 1)) * SR))
        L = int(round(2 * n * SR))
        o = int(round(2 * cum * SR))
        pre_s = int(pre * SR) if i > 0 else 0
        post_next = int(M[i + 1][3] * SR) if i + 1 < len(M) else 0
        pre_next = int(M[i + 1][2] * SR) if i + 1 < len(M) else 0
        seg = src[a - pre_s: a + L + post_next].copy()
        env = np.ones(len(seg), np.float32)
        # entrada: de o−pre a o+post_prev (post del tramo anterior = M[i][3])
        post_prev = int(post * SR) if i > 0 else 0
        r = pre_s + post_prev
        if r > 0:
            th = np.linspace(0, np.pi / 2, r, endpoint=False)
            env[:r] = np.sin(th)
        elif i > 0:
            env[:int(0.005 * SR)] = np.linspace(0, 1, int(0.005 * SR))
        # salida: de o+L−pre_next a o+L+post_next
        r2 = pre_next + post_next
        if r2 > 0:
            th = np.linspace(0, np.pi / 2, r2, endpoint=False)
            env[len(seg) - r2:] = np.cos(th)
        elif i + 1 < len(M):
            env[-int(0.005 * SR):] = np.linspace(1, 0, int(0.005 * SR))
        o0 = o - pre_s
        out[o0:o0 + len(seg)] += seg * env[:, None]
        cum += n
    y = out[:N]
    y[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    return y, M, info


def grafica(y, M, nombre, ruta):
    from PIL import Image, ImageDraw, ImageFont
    W, H, ML = 2400, 360, 70
    im = Image.new('RGB', (W, H), (18, 12, 16))
    d = ImageDraw.Draw(im)
    try:
        f1 = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 15)
        f2 = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 17)
    except Exception:
        f1 = f2 = ImageFont.load_default()
    px = lambda t: ML + t * (W - ML - 12) / DUR
    for g in GOLPES + [118.0]:
        d.line([px(g), 40, px(g), H - 40], fill=(220, 165, 44), width=2)
        d.text((px(g) - 16, 22), '%g s' % g, fill=(244, 198, 78), font=f2)
    cum = 0
    for k0, n, _, _ in M:
        d.line([px(2 * cum), 60, px(2 * cum), H - 40], fill=(110, 80, 86), width=1)
        d.text((px(2 * cum) + 3, 62), 'F%d' % k0, fill=(150, 120, 126), font=f1)
        cum += n
    for k in range(60):
        s = y[int(2 * k * SR):int(2 * (k + 1) * SR)]
        h = max(0, rms_db(s) + 50) / 40 * (H - 120)
        d.rectangle([px(2 * k) + 1, H - 40 - h, px(2 * k + 2) - 1, H - 40], fill=(224, 0, 10) if nombre == 'A' else (36, 201, 169))
    for t in range(0, 121, 10):
        d.text((px(t) - 8, H - 30), str(t), fill=(170, 150, 150), font=f1)
    d.text((8, 4), 'Música %s editada a la rejilla: nivel por compás, golpes de la rejilla en dorado, tramos de la fuente (F = compás de la fuente) en gris' % nombre,
           fill=(240, 235, 235), font=f2)
    im.save(ruta)


# ── mezcla con voces ─────────────────────────────────────────────────────────────────
def eq_mid(y):
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'equalizer=f=1800:t=q:w=0.7:g=-4,equalizer=f=350:t=q:w=1:g=-2', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    return np.frombuffer(p.communicate(y.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[:len(y)]


def mezclar(musica, voces, tabla, salida, video_in=None, video_out=None, mus_lufs=-22.0, margen=8.0, sfx_fn=None):
    M = cargar(musica)[:int(DUR * SR)]
    V = cargar(voces)[:int(DUR * SR)]
    N = len(V)
    M = M[:N]
    M = M * 10 ** ((mus_lufs - lufs(M)) / 20)
    Meq = eq_mid(M)
    lineas = [l for l in json.load(open(tabla)) if l['activa'] and l['id'] != '12d']
    # profundidad de ducking por toma: la voz queda `margen` dB por encima de la cama (entre −3 y −12 dB)
    curva = np.zeros(N, np.float32)   # dB, ≤ 0
    informe = []
    for l in lineas:
        a, b = int(l['inicio'] * SR), min(N, int(l['fin'] * SR))
        rv, rm = rms_db(V[a:b]), rms_db(M[a:b])
        prof = float(np.clip(min(0.0, rv - margen - rm), -12.0, -3.0))
        sube, baja = 0.12, 0.35
        i0, i1, i2, i3 = [int(round(t * SR)) for t in (l['inicio'] - sube, l['inicio'], l['fin'], l['fin'] + baja)]
        seg = np.zeros(N, np.float32)
        s0 = max(0, i0)
        seg[s0:i1] = prof * np.linspace((s0 - i0) / (i1 - i0) if s0 > i0 else 0, 1, i1 - s0, endpoint=False)
        seg[i1:i2] = prof
        e3 = min(N, i3)
        seg[i2:e3] = prof * np.linspace(1, 0, e3 - i2, endpoint=False)
        curva = np.minimum(curva, seg)
        informe.append((l['id'], l['inicio'], l['fin'], prof))
    # protección de los golpes: cerca de 34, 72, 100 y 110 s el ducking no pasa de −2.5 dB
    for g in GOLPES:
        w = np.zeros(N, np.float32)
        a, b = int((g - 0.15) * SR), int((g + 0.55) * SR)
        w[a:b] = 1
        w = np.convolve(w, np.hanning(int(0.1 * SR)) / np.hanning(int(0.1 * SR)).sum(), 'same')
        curva = curva * (1 - w) + np.maximum(curva, -2.5) * w
    amt = np.clip(curva / -8.0, 0, 1)[:, None]
    cama = (M * (1 - amt) + Meq * amt) * (10 ** (curva / 20))[:, None]
    y = cama + V
    if sfx_fn:   # efectos: se calculan sobre la cama ya con ducking, para que su nivel sea relativo a lo que se oye
        y = y + sfx_fn(cama, V, lineas)
    y = y * 10 ** ((-14.0 - lufs(y)) / 20)
    p = subprocess.Popen([FFMPEG, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                          'alimiter=limit=0.84:attack=3:release=60:level=disabled', '-f', 'f32le', '-'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    y = np.frombuffer(p.communicate(y.astype(np.float32).tobytes())[0], np.float32).reshape(-1, 2)[:N]
    escribir(salida, y)
    # margen real de cada toma sobre la cama ya mezclada (misma ganancia que y)
    print('TOMAS (id, inicio–fin, ducking dB):')
    for i, a, b, pr in informe:
        ia, ib = int(a * SR), min(N, int(b * SR))
        print('  %-12s %7.2f–%7.2f  duck %+5.1f dB   voz sobre la cama %+5.1f dB' % (
            i, a, b, pr, rms_db(V[ia:ib]) - rms_db(cama[ia:ib])))
    print('mezcla final: %.1f LUFS, pico %.1f dBFS' % (lufs(y), 20 * np.log10(np.abs(y).max())))
    if video_in:
        subprocess.check_call([FFMPEG, '-v', 'error', '-y', '-i', video_in, '-i', salida, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                               '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', video_out])
        print('video:', video_out)


if __name__ == '__main__':
    if sys.argv[1] == 'armar':
        y, M, info = armar(sys.argv[2])
        y = y * min(1.0, 10 ** (-1 / 20) / (np.abs(y).max() + 1e-9))   # sin recortes en el WAV de 16 bits (la fuente trae picos sobre 0 dBFS)
        escribir(sys.argv[3], y)
        cum = 0
        print('TRAMOS (compás de salida → fuente):')
        for k0, n, pre, post in M:
            print('  salida %2d–%2d (%6.1f–%6.1f s) ← fuente %2d–%2d' % (cum + 1, cum + n, 2 * cum, 2 * (cum + n), k0, k0 + n - 1))
            cum += n
        print('COSTURAS (etiqueta, elegido, salto dB, 3 mejores):')
        for et, c, cs, top in info:
            print('  %-36s %3d  %.1f dB   %s' % (et, c, cs, [(c2, round(c1, 1)) for c1, c2 in top]))
        print('duración %.3f s, %.1f LUFS, pico %.1f dBFS' % (len(y) / SR, lufs(y), 20 * np.log10(np.abs(y).max())))
        if len(sys.argv) > 4:
            grafica(y, M, sys.argv[2], sys.argv[4])
    else:
        mezclar(*sys.argv[2:])
