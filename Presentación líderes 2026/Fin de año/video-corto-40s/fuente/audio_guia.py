#!/usr/bin/env python3
"""Música guía + efectos del teaser (60 s, 120 BPM, 4/4, 30 compases), sintetizados con numpy.

Es la pista de PRUEBA de la v0: marca dónde caen los golpes y los remates para que la animación y la
música lleguen juntas al efecto wow. No es la música final (esa la genera Lyria; ver el check list).
Sale en WAV estéreo de 48 kHz y el final se pliega sobre el inicio, para que el loop no tenga corte.

Uso: python3 audio_guia.py salida.wav
"""
import sys
import wave
import os
V3 = bool(os.environ.get('V3'))            # V3=1: línea de tiempo de 66.5 s (apertura 5 s, plazos 6 s, entregas 7.5 s)
SFX = bool(os.environ.get('SFX_ONLY'))   # SFX_ONLY=1: solo golpes, barridos, campanas y chispas (la música la pone Lyria)
import numpy as np

SR = 48000
BPM = 120
BEAT = 60.0 / BPM            # 0.5 s
BAR = 4 * BEAT               # 2.0 s
DUR = 66.5 if V3 else 60.0
PAD_TAIL = 5.0               # segundos extra que luego se pliegan sobre el inicio (loop)
N = int((DUR + PAD_TAIL) * SR)
rng = np.random.default_rng(7)

L = np.zeros(N)
R = np.zeros(N)
WL = np.zeros(N)  # bus con reverb
WR = np.zeros(N)

def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

def put(sig, t0, gain=1.0, pan=0.0, wet=0.0, bus=None):
    """Suma `sig` en t0 (s). pan -1..1, wet = fracción que va a la reverb."""
    i0 = int(round(t0 * SR))
    if i0 >= N or i0 + len(sig) <= 0:
        return
    a = max(0, -i0)
    b = min(len(sig), N - i0)
    seg = sig[a:b] * gain
    th = (pan + 1) * np.pi / 4
    gl, gr = np.cos(th), np.sin(th)
    i1 = i0 + a
    L[i1:i1 + len(seg)] += seg * gl * (1 - wet)
    R[i1:i1 + len(seg)] += seg * gr * (1 - wet)
    if wet > 0:
        WL[i1:i1 + len(seg)] += seg * gl * wet
        WR[i1:i1 + len(seg)] += seg * gr * wet

if V3:
    _put_v2 = put
    def _tm(t):   # v2 → v3: 0–33 +2 · 37–42 +4 · 47–60 +6.5 · [33,37) y [42,47) son escenas nuevas (se suenan abajo)
        if 33 <= t < 37 or 42 <= t < 47:
            return None
        return t + (2 if t < 33 else 4 if t < 42 else 6.5)
    def put(sig, t0, gain=1.0, pan=0.0, wet=0.0, bus=None):
        t1 = _tm(t0)
        if t1 is not None:
            _put_v2(sig, t1, gain, pan, wet, bus)

def tt(d):
    return np.arange(int(d * SR)) / SR

def env_ad(d, a=0.005, dec=0.2):
    t = tt(d)
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / dec)
    return e

def fft_filter(x, lo=None, hi=None, slope=4):
    """Filtro suave en frecuencia (paso alto `lo`, paso bajo `hi`)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** slope)
    if hi:
        g *= 1 / (1 + (f / hi) ** slope)
    return np.fft.irfft(X * g, n)

def noise(d):
    return rng.standard_normal(int(d * SR))

# ── instrumentos ────────────────────────────────────────────────────────────────────────────
def kick(vel=1.0):
    t = tt(0.55)
    f = 45 + 95 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / 0.20)
    click = fft_filter(noise(0.02), lo=2000) * np.exp(-tt(0.02) / 0.004)
    out = body * 1.0
    out[:len(click)] += click * 0.25
    return out * vel

def boom(d=1.8):
    t = tt(d)
    f = 34 + 40 * np.exp(-t / 0.25)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.7)

def clap():
    out = np.zeros(int(0.35 * SR))
    for k, d in enumerate([0, 0.012, 0.026]):
        n = noise(0.18)
        n = fft_filter(n, lo=900, hi=5500) * np.exp(-tt(0.18) / (0.012 if k < 2 else 0.07))
        i = int(d * SR)
        out[i:i + len(n)] += n
    return out / (np.abs(out).max() + 1e-9)

def hat(open_=False):
    d = 0.16 if open_ else 0.05
    n = fft_filter(noise(d), lo=6500) * np.exp(-tt(d) / (0.06 if open_ else 0.012))
    return n / (np.abs(n).max() + 1e-9)

def bells(d=0.45, base=3200):
    """Cascabel de trineo: parciales agudos inarmónicos."""
    t = tt(d)
    out = np.zeros_like(t)
    for m, a in [(1.0, 1.0), (1.34, .8), (1.78, .7), (2.31, .5), (2.93, .35)]:
        out += a * np.sin(2 * np.pi * base * m * t + rng.uniform(0, 6.28))
    return out * np.exp(-t / 0.09) / 3.3

def chime(midi, d=2.2):
    t = tt(d)
    f = hz(midi)
    out = np.zeros_like(t)
    for m, a, dec in [(1, 1.0, 1.4), (2.76, .5, .7), (5.4, .3, .4), (8.9, .15, .2)]:
        out += a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dec)
    return out * np.minimum(1, t / 0.003) * 0.5

def pluck(midi, d=0.5):
    t = tt(d)
    f = hz(midi)
    out = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t / 0.08)
           + 0.2 * np.sin(2 * np.pi * f * 9.9 * t) * np.exp(-t / 0.03)) * np.exp(-t / 0.22)
    return out * np.minimum(1, t / 0.002) * 0.55

def pad(midis, d, a=0.8, r=1.2, bright=6):
    """Colchón: varias voces con armónicos suaves y pequeño desafinado."""
    t = tt(d)
    out = np.zeros_like(t)
    for m in midis:
        for det in (-0.06, 0.0, 0.06):
            f = hz(m + det)
            for h in range(1, bright + 1):
                out += np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28)) / h ** 1.3
    env = np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (d - t) / r))
    return out * env / (len(midis) * 3 * 1.6)

def bass(midi, d=0.5):
    t = tt(d)
    f = hz(midi)
    out = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    return out * np.minimum(1, t / 0.006) * np.exp(-t / 0.5) * np.minimum(1, (d - t) / 0.03).clip(0, 1) * 0.8

def brass(midis, d=1.6):
    """Golpe de metales: sierra aditiva que se cierra al decaer."""
    t = tt(d)
    out = np.zeros_like(t)
    for m in midis:
        f = hz(m)
        for h in range(1, 13):
            out += np.sin(2 * np.pi * f * h * t) / h * np.exp(-t * (0.5 + 0.55 * h))
    env = np.minimum(1, t / 0.02) * np.exp(-t / 0.9)
    return out * env / (len(midis) * 1.2)

def riser(d, f0=250, f1=3200):
    t = tt(d)
    k = (t / d) ** 2
    f = f0 * (f1 / f0) ** (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) * 0.4 + np.sin(ph * 1.5) * 0.18
    nz = fft_filter(noise(d), lo=1800) * 0.9
    return (tone + nz) * k * (1 + 0.25 * np.sin(2 * np.pi * (4 + 14 * t / d) * t))

def whoosh(d=0.6):
    t = tt(d)
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    n = fft_filter(noise(d), lo=500, hi=6000, slope=3) * e
    return n / (np.abs(n).max() + 1e-9) * 0.7

def crash(d=2.4):
    n = fft_filter(noise(d), lo=3500) * np.exp(-tt(d) / 0.8)
    return n / (np.abs(n).max() + 1e-9)

def spark(d=0.7):
    t = tt(d)
    out = np.zeros_like(t)
    for f, a in [(2637, 1.0), (3951, .6), (5274, .35)]:
        out += a * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.22)
    gl = fft_filter(noise(d), lo=7000) * np.exp(-t / 0.08) * 0.6
    return (out + gl) * np.minimum(1, t / 0.002) * 0.4

# ── música: do–sol–la menor–fa, un acorde por compás (20 compases) ────────────────────────────
CH = [dict(root=36, tri=[48, 52, 55], arp=[60, 64, 67, 72]),     # C
      dict(root=31, tri=[43, 47, 50], arp=[59, 62, 67, 71]),     # G
      dict(root=33, tri=[45, 48, 52], arp=[57, 60, 64, 69]),     # Am
      dict(root=29, tri=[41, 45, 48], arp=[57, 60, 65, 69])]     # F

def chord_at(bar):
    return CH[bar % 4]

# energía de cada tramo (afecta ganancias de capas)
def sec(t):
    if t < 3: return 'intro'
    if t < 9: return 'a'        # 1.1 millones
    if t < 23: return 'b'       # sellers: red +1,000, tarjeta de título, portal
    if t < 28: return 'c'       # +40 %
    if t < 33: return 'd'       # sitio público y mapa
    if t < 37: return 'e'       # plazos fijos
    if t < 42: return 'f'       # créditos
    if t < 47: return 'peak'    # entregas
    if t < 54: return 'socios'
    return 'cierre'

# curva de energía del acompañamiento (dB). Los golpes de remate no la usan: siempre pegan fuerte.
GC = [(0, 0), (8.9, 0), (9.0, -5.5), (13.0, -5.5), (13.6, -4.0), (16.9, -4.0), (17.0, -3.0), (22.9, -3.0),
      (23.0, -2.5), (27.9, -2.5), (28.0, -4.5), (36.9, -4.5), (37.0, -3.0), (39.5, -2.0), (42.0, 0.0), (46.9, 0.0),
      (47.0, -3.5), (53.4, -3.5), (53.5, -7.0), (54.0, 0.0), (60.0, 0.0)]
def gc(t):
    return 10 ** (np.interp(t, [a for a, _ in GC], [b for _, b in GC]) / 20)

def putg(sig, t0, gain=1.0, pan=0.0, wet=0.0):
    put(sig, t0, gain * gc(t0), pan, wet)

# 1) shimmer continuo y periódico (se mezcla con el del inicio al cerrar el loop)
t = np.arange(N) / SR
shim = np.zeros(N)
for k, f in enumerate([2093.0, 2637.0, 3136.0, 3520.0, 4186.0]):
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * (k + 3) * t / DUR + k)   # periodos que dividen exacto 60 s
    shim += np.sin(2 * np.pi * f * t + k) * lfo
shim *= 0.012
# subida suave al inicio (0–0.5 s: «silencio + shimmer») y cola larga al final (57.5–60)
lvl = np.ones(N) * 0.55
lvl += 0.45 * np.exp(-np.clip(t - 0.0, 0, None) / 0.35) * (t < 3)
lvl += 0.6 * np.clip((t - 57.5) / 2.0, 0, 1) * (t >= 57.5) * (t < 60.0)
shim *= lvl
if not SFX: put(shim[:int((DUR) * SR)], 0, 1.0, 0, wet=0.4)

# 2) pads por compás
for bar in range(0 if SFX else 30):
    t0 = bar * BAR
    c = chord_at(bar)
    s = sec(t0)
    if t0 < 9:
        g = 0.20 if t0 >= 2 else 0.12
    elif s == 'peak':
        g = 0.26
    elif s == 'socios':
        g = 0.22
    elif s == 'cierre':
        g = 0.28
    else:
        g = 0.22
    putg(pad(c['tri'], BAR + 0.8, a=0.5, r=0.8), t0, g, -0.2, wet=0.35)
    putg(pad([m + 12 for m in c['tri']], BAR + 0.8, a=0.7, r=0.8, bright=4), t0, g * 0.7, 0.3, wet=0.45)

# 3) riser inicial 0.5 → 3.0 y el golpe grande
put(riser(2.5, 250, 3000), 0.5, 0.5, 0, wet=0.2)
put(whoosh(0.5), 2.5, 0.6, 0.0)
put(crash(3.2), 3.0, 0.38, 0, wet=0.4)
put(boom(2.4), 3.0, 0.95, 0)
put(kick(1.0), 3.0, 1.0)
put(brass([48, 55, 60, 64, 67], 1.8), 3.0, 0.8, 0, wet=0.35)
put(spark(), 3.0, 0.5, 0.4)

# 4) groove: bombo sobre el pulso, cada tramo con su patrón
def kick_pattern(t0, t1, mode):
    b = t0
    while b < t1 - 1e-6:
        beat_in_bar = int(round((b % BAR) / BEAT))
        if mode == 'sparse' and beat_in_bar in (0, 2):
            put(kick(0.85), b, 0.9)
        elif mode == 'four':
            putg(kick(1.0), b, 1.25)
        b += BEAT

if not SFX: kick_pattern(3.5, 6.5, 'sparse')                # 3–6.5: bombo en 1 y 3 (primer golpe ya sonó a las 3.0)
if not SFX: kick_pattern(7.0, 8.5, 'sparse')                # 7–8.5: tras el golpe de 1.1 M queda solo el pulso, para que la cifra respire
if not SFX: kick_pattern(9.0, 54.0 - 0.5, 'four')            # 9–53.5: cuatro por piso desde que entra la red de sellers
# 6.5: remate del 1.1 millones; 7.8–9.0 sube la tensión hacia sellers
put(boom(1.2), 6.5, 0.7)
put(crash(1.8), 6.5, 0.28, 0, wet=0.4)
put(riser(1.0, 400, 3600), 5.5, 0.45, 0, wet=0.25)
put(whoosh(0.5), 6.5, 0.7)
put(riser(1.2, 350, 3400), 7.8, 0.4, 0, wet=0.25)
# filtros de apertura en cada corte importante (9 sellers · 13.5 tarjeta de título · 23 +40 % · 28 sitio · 33 plazos · 37 créditos · 42 entregas · 47 socios)
for cut in (9, 13.5, 23, 28, 33, 37, 42, 47):
    put(whoosh(0.6), cut - 0.45, 0.45, 0.0)

# 5) ritmo: palmas, hats, cascabeles, arpegio y bajo
b = 9.0
while b < 54.0 - 1e-6 and not SFX:
    s = sec(b)
    bi = int(round((b % BAR) / BEAT))
    off = b + BEAT / 2
    if b >= 13.5 and bi in (1, 3) and b < 53.5:
        putg(clap(), b, 0.7, 0.05, wet=0.2)
    if b < 53.5:
        putg(hat(False), off, 0.26, 0.35)
        if b >= 17:
            putg(hat(False), b + BEAT / 4, 0.11, -0.3)
            putg(hat(False), b + 3 * BEAT / 4, 0.11, -0.3)
    if b < 53.5:
        putg(bells(), b + BEAT / 2, 0.18, rng.uniform(-0.6, 0.6), wet=0.25)
        if s in ('peak', 'f', 'e'):
            putg(bells(0.3, 3800), b, 0.14, rng.uniform(-0.6, 0.6), wet=0.3)
    b += BEAT

# bajo en corcheas (a partir de 7), con pulso más marcado desde 24
b = 9.0
while b < 53.5 and not SFX:
    bar = int(b // BAR)
    root = chord_at(bar)['root']
    s = sec(b)
    step = BEAT / 2
    k = int(round((b % BAR) / step))
    pat = [0, 0, 12, 0, 0, 0, 7, 0] if b < 37 else [0, 12, 0, 12, 0, 12, 7, 12]
    gain = 0.55 if b < 37 else 0.6
    putg(bass(root + pat[k % 8], step * 0.95), b, gain * 1.3)
    b += step

# arpegio tipo marimba desde 9 (corcheas), se abre desde 17 con un segundo plano en el otro canal
b = 9.0
order = [0, 1, 2, 3, 2, 1, 2, 3]
while b < 54.0 - 0.01 and not SFX:
    bar = int(b // BAR)
    arp = chord_at(bar)['arp']
    k = int(round((b % BAR) / (BEAT / 2)))
    s = sec(b)
    if s != 'socios' or (k % 2 == 0):
        n = arp[order[k % 8]]
        putg(pluck(n), b, 0.42, -0.35, wet=0.25)
        if b >= 17:
            putg(pluck(n + 12), b + BEAT / 4, 0.2, 0.55, wet=0.3)
    b += BEAT / 2

# 6) golpes de remate por escena (tiempos del video de 60 s)
# 11.4 · la red de sellers llega a +1,000 y se sostiene 2 s
put(boom(1.4), 11.4, 0.6)
put(spark(), 11.4, 0.5, 0.0)
put(crash(2.2), 11.4, 0.2, 0, wet=0.4)
for i, m in enumerate([84, 88, 91]):
    put(chime(m, 1.8), 11.45 + i * 0.12, 0.2, -0.3 + 0.3 * i, wet=0.5)
# 12.2–13.5 · se frena la red y sube un barrido hacia la tarjeta de título
put(riser(1.4, 300, 3800), 12.1, 0.5, 0, wet=0.3)
put(clap(), 13.25, 0.25)
# 13.5–16 · tarjeta «Portal de afiliación · autogestión de sellers»: golpe grave suave, y las letras suben con una escala de campanas
put(boom(1.8), 13.55, 0.8)
put(crash(2.4), 13.55, 0.3, 0, wet=0.45)
put(brass([48, 55, 60, 64], 1.4), 13.55, 0.5, 0, wet=0.4)
for i, m in enumerate([72, 76, 79, 84, 79, 84, 88, 91, 88, 91, 96]):      # una nota por cada ~0.13 s mientras las letras suben
    put(chime(m, 1.4), 13.65 + i * 0.13, 0.22, -0.6 + 0.12 * i, wet=0.5)
put(spark(), 15.1, 0.45, 0.2)
# 16.05–16.8 · las palabras viajan arriba y sube el portal: barrido ascendente y destello
put(whoosh(0.9), 15.85, 0.6, 0.0)
put(riser(0.9, 500, 3800), 15.95, 0.35, 0, wet=0.3)
put(spark(), 16.75, 0.5, -0.2)
put(boom(1.0), 16.4, 0.5)
# 17–21 · interacción del portal: clics, cambio de paso, chips y confirmación (tiempos del cursor ×1.1 desde 17.05 s)
def ptime(c): return 17.05 + (c - 9.45) * 1.1
for c in (9.93, 10.66, 10.95, 11.79, 12.11):
    put(chime(100, 0.25), ptime(c), 0.14, 0.0, wet=0.2)                    # clic suave
for c in (11.15, 12.28):
    put(whoosh(0.4), ptime(c) - 0.05, 0.28, 0.2)                           # cambio de paso
for i, m in enumerate([84, 88, 91, 96]):                                   # los cuatro chips de autogestión se encienden
    put(chime(m, 1.4), ptime(10.95 + i * 0.45) + 0.02, 0.24, -0.5 + 0.33 * i, wet=0.45)
put(spark(), ptime(12.98), 0.5, 0.0)                                       # barra completa: documentos listos
# 23 · +40 %
put(crash(3.0), 23.0, 0.35, 0, wet=0.4)
put(boom(1.6), 23.0, 0.9)
put(brass([48, 55, 59, 62, 67], 1.5), 23.0, 0.85, 0, wet=0.35)
put(spark(), 25.3, 0.45, 0.2)
# 28 · sitio público: se abre el estéreo
put(crash(2.0), 28.0, 0.25, 0, wet=0.4)
put(spark(), 30.3, 0.5, -0.2)
# 33–36 · plazos fijos: campanas
for i, m in enumerate([84, 88, 91, 96, 91, 88, 84, 79]):
    put(chime(m), 33.0 + i * 0.375, 0.34, -0.5 + 0.14 * i, wet=0.45)
# 37 · créditos
put(brass([53, 60, 65, 69], 1.2), 37.0, 0.55, 0, wet=0.3)
put(spark(), 39.35, 0.4, 0.3)
# 42–47 · entregas: punto más alto de la música
put(riser(2.0, 300, 4200), 40.0, 0.5, 0, wet=0.25)
put(crash(3.5), 42.0, 0.4, 0, wet=0.45)
put(boom(2.2), 42.0, 1.0)
put(brass([48, 55, 60, 64, 67, 72], 2.2), 42.0, 0.95, 0, wet=0.35)
for k in range(8):                                                     # redoble de caja
    put(clap(), 43.0 + k * 0.25 if k < 4 else 43.0 + 1.0 + (k - 4) * 0.125, 0.35 + 0.05 * k, 0)
put(spark(), 44.35, 0.5, 0.0)
put(crash(2.0), 44.35, 0.3, 0, wet=0.4)

# 47–53 · socios: cada logo llega con un barrido y se asienta con una campana (mismo orden y ritmo que el video)
for n, i_slot in enumerate([0, 5, 1, 4, 2, 3]):
    t0 = 47.0 + 0.55 + n * 0.38
    pan = (((i_slot % 3) - 1) * 0.7)
    put(whoosh(0.55), t0 + 0.1, 0.3, pan)
    put(chime(84 + [0, 2, 4, 7, 9, 12][n], 1.8), t0 + 0.84, 0.26, pan, wet=0.5)
    put(spark(), t0 + 0.84, 0.28, pan, wet=0.35)
put(spark(), 50.9, 0.4, 0.0)                      # la red dorada los enlaza
# 52.4–54 sube la tensión; 53.5–54 se corta el bajo y el bombo y se queda el aire
put(riser(1.6, 300, 4500), 52.4, 0.6, 0, wet=0.3)
put(whoosh(0.8), 53.2, 0.6)
put(clap(), 53.75, 0.3)
# 54: golpe final
put(crash(4.0), 54.0, 0.45, 0, wet=0.5)
put(boom(2.6), 54.0, 1.0)
put(kick(1.0), 54.0, 1.0)
put(brass([48, 55, 60, 64, 67, 72], 2.6), 54.0, 1.0, 0, wet=0.4)
put(pad([48, 55, 60, 64, 67, 72], 4.6, a=0.15, r=2.4), 54.0, 0.32, 0, wet=0.6)
put(spark(), 54.5, 0.45, -0.3)

if V3:
    put = _put_v2    # a partir de aquí los tiempos son los de la v3
    # 0–5 · apertura: chispa que crece, estallido a 1.0 s y las letras del título suben con una escala de campanas (el golpe de 5.0 viene de la v2)
    put(riser(2.6, 220, 2400), 0.3, 0.3, 0, wet=0.3)
    put(whoosh(0.5), 0.8, 0.45, 0.0)
    put(spark(), 1.0, 0.5, 0.0)
    put(boom(1.6), 2.3, 0.55)
    for i, m in enumerate([72, 76, 79, 84, 79, 84, 88, 91, 88, 91, 96]):
        put(chime(m, 1.4), 2.4 + i * 0.09, 0.2, -0.6 + 0.12 * i, wet=0.5)
    put(spark(), 3.3, 0.4, 0.2)
    # 35–41 · plazos fijos: las letras suben, las palabras entran una a una y una pasada de brillo cruza el título
    put(boom(1.8), 35.3, 0.7)
    put(crash(2.4), 35.3, 0.28, 0, wet=0.45)
    put(brass([48, 55, 60, 64], 1.4), 35.3, 0.45, 0, wet=0.4)
    for i, m in enumerate([72, 76, 79, 84, 79, 84, 88, 91, 88, 91, 96, 98]):
        put(chime(m, 1.4), 35.4 + i * 0.05 * 1.0 + i * 0.03, 0.22, -0.6 + 0.1 * i, wet=0.5)
    put(spark(), 36.2, 0.45, 0.0)
    for n in range(7):
        put(chime(88 + (n % 4) * 3, 0.9), 36.6 + n * 0.13, 0.14, -0.4 + 0.13 * n, wet=0.4)
    put(whoosh(0.8), 38.0, 0.5, 0.0)
    put(spark(), 38.15, 0.5, 0.0)
    for i, m in enumerate([84, 88, 91, 96, 91, 88, 84, 79]):
        put(chime(m), 38.6 + i * 0.375, 0.26, -0.5 + 0.14 * i, wet=0.45)
    put(whoosh(0.6), 40.55, 0.45, 0.0)               # corte a créditos
    # 46–53.5 · entregas: impacto de corte, Shop (47.5) y restaurantes (48.45) aterrizan, se juntan y llega el total (51.15)
    put(crash(3.5), 46.0, 0.4, 0, wet=0.45)
    put(boom(2.2), 46.0, 1.0)
    put(brass([48, 55, 60, 64, 67, 72], 2.2), 46.0, 0.9, 0, wet=0.35)
    put(boom(1.2), 47.5, 0.6); put(spark(), 47.5, 0.5, -0.2); put(chime(84, 1.8), 47.55, 0.26, -0.3, wet=0.5)
    put(boom(1.2), 48.45, 0.6); put(spark(), 48.45, 0.5, 0.2); put(chime(91, 1.8), 48.5, 0.26, 0.3, wet=0.5)
    put(riser(1.15, 350, 4200), 50.0, 0.55, 0, wet=0.25)
    put(whoosh(0.7), 50.45, 0.55, 0.0)
    put(crash(3.8), 51.15, 0.45, 0, wet=0.5)
    put(boom(2.4), 51.15, 1.0)
    put(brass([48, 55, 60, 64, 67, 72], 2.4), 51.15, 0.95, 0, wet=0.35)
    put(spark(), 51.15, 0.5, 0.0)
    put(whoosh(0.6), 53.05, 0.45, 0.0)               # corte a socios

# ── reverb (cola larga) y pliegue del final sobre el inicio ────────────────────────────────────
def reverb(x, rt=3.2):
    n_ir = int(rt * SR)
    t = np.arange(n_ir) / SR
    ir = rng.standard_normal(n_ir) * np.exp(-t / (rt / 5.2))
    ir = fft_filter(ir, lo=180, hi=7500, slope=2)
    ir[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    ir /= np.sqrt(np.sum(ir ** 2))
    size = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    y = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: len(x)]
    return y

rl = reverb(WL, 3.4)
rr = reverb(WR, 3.6)
L += rl * 0.9
R += rr * 0.9

# sidechain suave: los pads y la reverb «respiran» con el bombo desde 9 s (aplicado al mix menos bombo sería
# ideal; aquí se aplica un pequeño bombeo global para dar pulso)
tg = np.arange(N) / SR
ph = np.mod(tg, BEAT)
pump = np.where((tg >= 9.0) & (tg < 53.6) & (not SFX), 1 - 0.30 * np.exp(-ph / 0.11), 1.0)
L *= pump
R *= pump

# plegar la cola (lo que pasa de 60 s) sobre el inicio → loop sin corte
nfold = int(DUR * SR)
tailL, tailR = L[nfold:].copy(), R[nfold:].copy()
L, R = L[:nfold].copy(), R[:nfold].copy()
L[:len(tailL)] += tailL
R[:len(tailR)] += tailR

# ── masterización ligera: mono-bajo, limitador suave, normalización a -1 dBFS ──────────────────
mid = (L + R) / 2
side = (L - R) / 2
side = fft_filter(side, lo=140, slope=4)   # lo grave queda al centro
L, R = mid + side, mid - side
def softclip(x, drive=1.15):
    return np.tanh(x * drive) / np.tanh(drive)
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = L / peak * 0.8, R / peak * 0.8
L, R = softclip(L), softclip(R)
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = L / peak * 0.89, R / peak * 0.89            # ≈ -1 dBFS

# micro fundido para que el loop no haga clic
fade = int(0.003 * SR)
for x in (L, R):
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)

out = sys.argv[1] if len(sys.argv) > 1 else 'guia.wav'
pcm = (np.stack([L, R], axis=1) * 32767).astype('<i2')
with wave.open(out, 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('listo', out, f'{len(L) / SR:.3f} s', 'pico', f'{max(np.abs(L).max(), np.abs(R).max()):.3f}')
