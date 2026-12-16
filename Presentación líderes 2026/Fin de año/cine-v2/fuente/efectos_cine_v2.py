#!/usr/bin/env python3
"""Efectos de sonido del cine v2 (120 s), sintetizados con numpy: no se descarga ni se genera nada fuera de esta máquina.

Los efectos se colocan sobre los eventos que se MIDIERON en el corte base (destellos, cortes, empujes y retrocesos de
cámara) y sobre los tiempos del dibujo de gráficos (cada cifra, rótulo y logo). Los que llevan altura (campanas, ticks
del contador, tañido de copas) se afinan a la tonalidad de la música elegida, que se estima de su cromagrama
(A: mi menor, B: re mayor); por eso hay un juego de efectos por versión de música.

Nivel: cada evento se fija relativo a la música que suena en ese momento (ya con el ducking de las voces), no en
absoluto; así los golpes pesan igual en la versión A, que cae a una parada en 100 s, y en la B, que sube.
Los efectos ceden ante las voces: −4 dB (ambiente) y −5 dB (golpes sin los graves) mientras habla alguien, y ninguno pasa del
nivel de la voz que suena en su ventana (tope: voz +0.5 dB para los golpes grandes, voz −2.5 dB para el resto, antes de esos −4/−5 dB).

Uso:
  python3 efectos_cine_v2.py mezclar <musica.wav> <voces_stem.wav> <voces_tabla.json> <mezcla.wav> [<video_in> <video_out>] [<efectos_solos.wav>]
  python3 efectos_cine_v2.py tabla <salida.json>
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import musica_cine_v2 as MC  # noqa: E402

SR = MC.SR
DUR = MC.DUR
rng = np.random.default_rng(11)
NOTAS = 'do do# re re# mi fa fa# sol sol# la la# si'.split()

# ── eventos ────────────────────────────────────────────────────────────────────────────────────
# (tipo, tiempo s, parámetros, nivel relativo a la música en dB, comentario)
# riser: t = instante en que llega el golpe (el riser empieza d s antes)
EVENTOS = []


def ev(tipo, t, rel, nota='', **kw):
    EVENTOS.append(dict(tipo=tipo, t=float(t), rel=float(rel), nota=nota, **kw))


# cifras: bloque stat(t0): el número cuenta de t0+0.2 a t0+1.7 (eOut cúbico) y remata con un rebote en t0+1.7
def cifra(t0, k, nombre):
    ev('aire', t0, -13, 'entra el bloque «%s»' % nombre, d=0.55)
    ev('contador', t0 + 0.2, -15, 'cuenta de %s' % nombre, d=1.5)
    ev('campana', t0 + 1.7, -9, 'cifra «%s» llega a su valor' % nombre, grado=k)


# 01 · apertura
ev('texto', 0.8, -13, 'rótulo «Cierre de resultados 2026»')
ev('barrido', 8.55, -8, 'destello de 9.1 s: cierra la apertura', d=0.6, sube=True)
ev('golpe', 9.15, -7, 'destello de 9.1 s', fuerza='suave')
# 02 · 1.1 millones de productos (11.0–17.6)
cifra(11.0, 0, 'productos')
ev('barrido', 17.0, -6, 'el plano retrocede (16.4–20.5 s): corte a sellers en 18.8 s', d=1.9, sube=False)
ev('golpe', 18.8, -5, 'corte a sellers (18.8 s)', fuerza='suave')
# 03 · +1,000 sellers (18.6–25.8)
cifra(18.6, 1, 'sellers')
ev('riser', 25.2, -5, 'empuje de cámara 23.9–25.2 s', d=1.3)
ev('golpe', 25.2, -1, 'destello de 25.2 s (el más brillante antes del 34)', fuerza='medio', chispas=0.9)
ev('barrido', 25.3, -8, 'retroceso tras el destello', d=1.2, sube=False)
# 04 · +40 % (27.6–33.4)
cifra(27.6, 2, '+40 %')
ev('riser', 34.0, -4, 'sube hasta el golpe de 34 s (música: entrada del tutti en A, golpe natural en B)', d=3.0)
ev('chispas', 32.05, -10, 'destello de 32.1 s', d=0.5, dens=14)
ev('golpe', 34.0, 1.5, 'GOLPE 34 s: corte al nuevo bloque y destello (rejilla de la música)', fuerza='grande', chispas=1.0)
# 05 · homologamos experiencias (36.0–45.6)
ev('texto', 36.0, -13, 'rótulo «Homologamos experiencias»')
# v6: la laptop «entra a la pantalla» de 40.35 a 41.65 s, se queda hasta 45.15 s y sale hasta 46.4 s (componer_pantallas_v6.py)
ev('barrido', 40.35, -9, 'empuje: entra a la pantalla de la laptop', d=1.3, sube=True)
ev('riser', 41.65, -9, 'la pantalla llena el cuadro (41.65 s)', d=2.5)
ev('golpe', 41.65, -6, 'la pantalla llena el cuadro', fuerza='suave')
ev('barrido', 45.15, -12, 'sale de la pantalla de la laptop', d=1.2, sube=False)
# 06 · portal de sellers (47.0–61.2)
ev('texto', 47.0, -13, 'rótulo «Portal de sellers»')
ev('texto', 49.15, -15, 'sub-rótulo «Afiliación»: la caja crece desde 49.0 s y el texto entra a 49.3 s (v8)')
ev('barrido', 52.05, -9, 'empuje: entra a la pantalla del portal (52.05–53.2 s)', d=1.15, sube=True)
ev('texto', 52.55, -15, 'rótulo inferior «Autogestión»')
ev('barrido', 56.15, -12, 'sale de la pantalla del portal (56.15–57.3 s)', d=1.1, sube=False)
ev('barrido', 57.5, -8, 'cambio de laptop B3→B4 bajo el destello cálido de 57.89 s', d=0.45, sube=True)
ev('golpe', 57.89, -6, 'destello del cambio de laptop (57.89 s)', fuerza='suave')
# 07 · sitio público
ev('barrido', 64.2, -10, 'el teléfono llena el cuadro (64.2–64.8 s)', d=0.7, sube=True)
ev('riser', 66.0, -4, 'luz que sube al destello de 66.0 s', d=3.5)
ev('golpe', 66.0, 0, 'destello de 66.0 s (el máximo de todo el video; cubre el cambio de teléfono a B5)', fuerza='medio', chispas=0.8)
ev('barrido', 66.2, -5, 'retroceso de 66.3 s al sitio público', d=1.0, sube=False)
ev('golpe', 66.33, -5, 'corte de 66.3 s', fuerza='suave')
ev('texto', 67.3, -13, 'rótulo «totalplayshop.mx»')
# 08 · plazos fijos
ev('riser', 72.0, -4, 'sube hasta el golpe de 72 s', d=2.0)
ev('golpe', 72.0, 1.5, 'GOLPE 72 s: entrada de la música y destello', fuerza='grande', chispas=1.0)
ev('texto', 73.2, -13, 'rótulo «Plazos fijos»')
ev('texto', 76.45, -15, 'frase «Nuevas alternativas para comprar en Totalplay Shop», palabra por palabra (v8)')
ev('riser', 79.55, -6, 'empuje 77.4–79.5 s', d=2.1)
ev('golpe', 79.55, -2, 'destello de 79.5 s', fuerza='medio', chispas=0.6)
ev('barrido', 80.0, -9, 'retroceso 80–82 s', d=1.0, sube=False)
# 09 · créditos
cifra(82.6, 3, 'créditos')
ev('riser', 88.45, -5, 'empuje a la tarjeta (86.7–88.8 s)', d=1.8)
ev('golpe', 88.45, -2, 'destello de 88.4 s', fuerza='medio')
ev('golpe', 88.8, -5, 'corte de 88.8 s', fuerza='suave')
# 10 · pedidos
# v8: dos cifras que se juntan. +170,000 en Shop (A0 = 91.1 s: cuenta 91.25–92.7), +32,000 en restaurantes (B0 = 93.0 s: cuenta 93.15–94.4);
# a 95.3 s se funden en un destello (pico 95.85 s) y llega «+200,000» (aterriza 95.75–96.4 s)
cifra(91.0, 4, '+170,000 pedidos en Shop')
ev('aire', 93.0, -14, 'entra el bloque «+32,000 restaurantes»', d=0.5)
ev('contador', 93.15, -16, 'cuenta de +32,000 restaurantes', d=1.25)
ev('campana', 94.4, -10, 'cifra «+32,000» llega a su valor', grado=2)
ev('barrido', 95.3, -9, 'las dos cifras se juntan (95.3–95.9 s)', d=0.6, sube=True)
ev('brillo', 95.8, -7, 'destello de la fusión (pico 95.85 s)', d=1.4)
ev('golpe', 95.85, -5, 'se funden: nace «+200,000»', fuerza='medio', chispas=0.7)
ev('campana', 96.1, -8, '«+200,000 pedidos entregados» aterriza', grado=4)
ev('riser', 98.28, -3, 'empuje de 96.4 a 98.2 s sobre las monedas', d=1.85)
ev('golpe', 98.28, 0, 'estalla el brillo de las monedas (98.2 s)', fuerza='medio', chispas=1.0)
ev('brillo', 98.95, -6, 'destello pleno de 99.0 s y polvo dorado', d=2.8)
ev('golpe', 100.0, 0, 'GOLPE 100 s: pasa de las monedas a la sala (rejilla de la música)', fuerza='grande')
ev('barrido', 100.0, -7, 'disolvencia a la sala de socios', d=0.9, sube=False)
# 11 · socios
ev('texto', 100.9, -13, 'rótulo «Crecemos con nuestros socios estratégicos»')
for i in range(6):
    ev('pluck', 101.6 + 0.35 * i, -12, 'logo %d de 6' % (i + 1), grado=i)
ev('riser', 110.0, -5, 'del giro a la mesa al brindis (107.2–110 s)', d=2.8)
ev('barrido', 108.8, -8, 'cruce de la sala a la fiesta (108.9–109.8 s)', d=0.8, sube=True)
ev('golpe', 110.0, 1.0, 'GOLPE 110 s: revela el brindis (rejilla de la música)', fuerza='grande', chispas=0.7)
# 12 · el brindis
ev('copa', 112.15, -4, 'choque de copas principal (112.15 s)', n=3, f=2350)
ev('copa', 112.55, -8, 'choque de copas (112.55 s)', n=2, f=2600)
ev('copa', 113.45, -8, 'choque de copas (113.45 s)', n=2, f=2450)
ev('copa', 114.15, -8, 'choque de copas (114.15 s)', n=2, f=2700)
ev('copa', 114.80, -6, 'último choque con destellos (114.8 s)', n=3, f=2500)
ev('chispas', 114.8, -9, 'chispas sobre las copas (114.8–115.6 s)', d=0.9, dens=26)
ev('texto', 114.0, -13, 'rótulo «Lo que logramos juntos…»')
ev('barrido', 116.45, -8, 'abre el plano de 116.6 s', d=0.7, sube=False)
ev('golpe', 116.62, -7, 'corte al plano abierto (116.6 s)', fuerza='suave')
ev('arpegio', 117.2, -6, 'rótulo «¡VAMOS POR MÁS EN 2027!»')
ev('logo', 118.0, -6, 'aparece el logo de Totalplay Shop, ahora grande y protagonista (la música cierra en 118 s)')
ev('chispas', 118.9, -13, 'reflejo dorado que recorre el logo (118.75–119.45 s)', d=0.8, dens=12)
ev('chispas', 118.0, -14, 'polvo del logo', d=1.2, dens=10)

# v8c · cierre largo (el video dura 125 s): el logo sube al centro, tintinea, un reflejo y un último destello (ver cine_v2.html, escena 12)
ev('barrido', 119.15, -11, 'el logo sube al centro del cuadro (119.0–120.4 s)', d=1.0, sube=True)
ev('chispas', 120.3, -15, 'polvo dorado del cierre (120.3–123 s)', d=2.7, dens=5)
ev('pluck', 120.80, -9, 'tintineo: destello de estrella 1', grado=1)
ev('pluck', 121.04, -9, 'tintineo: destello de estrella 4', grado=3)
ev('pluck', 121.23, -9, 'tintineo: destello de estrella 6', grado=2)
ev('pluck', 121.52, -9, 'tintineo: destello de estrella 9', grado=4)
ev('pluck', 121.77, -9, 'tintineo: destello de estrella 11', grado=3)
ev('pluck', 122.06, -9, 'tintineo: destello de estrella 14', grado=5)
ev('pluck', 122.27, -9, 'tintineo: destello de estrella 16', grado=4)
ev('pluck', 122.56, -9, 'tintineo: destello de estrella 19', grado=5)
ev('pluck', 122.82, -9, 'tintineo: destello de estrella 22', grado=3)
ev('pluck', 123.13, -9, 'tintineo: destello de estrella 25', grado=5)
ev('riser', 123.03, -6, 'la luz sube antes del último destello (el reflejo dorado recorre el logo de 122.6 a 123.3 s)', d=1.25)
ev('golpe', 123.05, -3.5, 'último destello del cierre (123.05 s)', fuerza='medio', chispas=1.2)
ev('brillo', 123.0, -6, 'brillo y campanas del último destello', d=2.4)
ev('logo', 123.05, -4.5, 'campana final del logo; se apaga con el fundido de 124.1 a 125 s')


# ── síntesis ───────────────────────────────────────────────────────────────────────────────────
def tt(d):
    return np.arange(int(round(d * SR))) / SR


def ruido(d):
    return rng.standard_normal(int(round(d * SR)))


def filtro(x, lo=None, hi=None, slope=4):
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g = g / (1 + (lo / np.maximum(f, 1e-3)) ** slope)
    if hi:
        g = g / (1 + (f / hi) ** slope)
    return np.fft.irfft(X * g, n)


def st(x, pan=0.0):
    th = (pan + 1) * np.pi / 4
    return np.stack([x * np.cos(th), x * np.sin(th)], 1)


def barrido_ruido(d, f0, f1, ancho=0.16, bandas=16):
    """Ruido de banda angosta cuyo centro cruza de f0 a f1 (Hz) en d s: de f0 < f1 sube, de f0 > f1 baja."""
    n = int(round(d * SR))
    t = np.arange(n) / SR
    out = np.zeros(n)
    for k in np.linspace(0, 1, bandas):
        fc = f0 * (f1 / f0) ** k
        out += filtro(rng.standard_normal(n), lo=fc / 1.4, hi=fc * 1.4, slope=2) * np.exp(-0.5 * ((t - k * d) / (d * ancho)) ** 2)
    return out / (np.abs(out).max() + 1e-9)


def rampa(n, a, b):
    return np.linspace(a, b, n)


def alinear(partes, largo):
    out = {}
    for k, v in partes.items():
        a = np.zeros((largo, 2))
        a[:min(largo, len(v))] = v[:largo]
        out[k] = a
    return out


class Tono:
    """Tonalidad estimada de la música: tónica, modo y grados de la escala pentatónica."""

    def __init__(self, pc, modo):
        self.pc, self.modo = pc, modo
        self.tri = [0, 3, 7] if modo == 'menor' else [0, 4, 7]
        self.penta = [0, 3, 5, 7, 10] if modo == 'menor' else [0, 2, 4, 7, 9]

    def hz(self, grado, octava):          # grado en semitonos sobre la tónica; octava MIDI-style (4 → do central)
        return 440.0 * 2 ** ((12 * (octava + 1) + self.pc + grado - 69) / 12)

    def sub(self):
        m = 24 + self.pc - (12 if self.pc > 6 else 0)
        return 440.0 * 2 ** ((m - 69) / 12)

    def escala(self, i, octava=5):         # i-ésima nota de la pentatónica subiendo
        o, g = divmod(i, 5)
        return self.hz(self.penta[g] + 12 * o, octava)

    def __str__(self):
        return '%s %s' % (NOTAS[self.pc], self.modo)


def estimar_tono(y):
    mayor = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    menor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    x = y.mean(1) if y.ndim == 2 else y
    N, w = 16384, np.hanning(16384)
    f = np.fft.rfftfreq(N, 1 / SR)
    m = (f > 65) & (f < 2100)
    pc = (np.round(12 * np.log2(np.maximum(f[m], 1) / 440) + 69) % 12).astype(int)
    ch = np.zeros(12)
    for i in range(0, len(x) - N, N // 2):
        np.add.at(ch, pc, np.abs(np.fft.rfft(x[i:i + N] * w))[m])
    ch /= ch.sum()
    mejor = max(((np.corrcoef(np.roll(p, t), ch)[0, 1], t, k) for t in range(12) for k, p in (('mayor', mayor), ('menor', menor))))
    return Tono(mejor[1], mejor[2])


def campana(f, d=2.2, brillo=1.0):
    """Campana de cristal: parciales inarmónicos de caída lenta."""
    t = tt(d)
    out = np.zeros_like(t)
    for m, a, dec in [(1, 1.0, 1.5), (2.0, .45, .9), (2.76, .35, .7), (5.4, .2 * brillo, .35), (8.9, .1 * brillo, .2)]:
        if f * m < 11000:
            out += a * np.sin(2 * np.pi * f * m * t + rng.uniform(0, 6.28)) * np.exp(-t / dec)
    return out * np.minimum(1, t / 0.004)


def pluck(f, d=0.5, dec=0.09):
    t = tt(d)
    out = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / (dec * .5))
    return out * np.minimum(1, t / 0.003) * np.exp(-t / dec)


def chispa_sonora(f, d=0.5):
    t = tt(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t / rng.uniform(.06, .2)) * np.minimum(1, t / 0.002)


def glitter(d, dens, tono, decae=True):
    """Chispas: notas agudas de la pentatónica en octavas 7 y 8, repartidas al azar y con paneo aleatorio."""
    n = int(round((d + 0.5) * SR))
    out = np.zeros((n, 2))
    k = int(dens * d)
    for _ in range(k):
        u = rng.random() ** (1.8 if decae else 1.0)
        i0 = int(u * d * SR)
        f = tono.escala(int(rng.integers(0, 6)), 7)
        c = chispa_sonora(f, 0.4) * rng.uniform(.25, 1.0)
        c = st(c, rng.uniform(-.8, .8))
        out[i0:i0 + len(c)] += c[:max(0, n - i0)]
    return out


def sintetizar(e, tono):
    """Devuelve (partes, ref) donde partes = {'S': graves, 'H': golpes, 'A': ambiente, 'W': envío a reverb} (todas estéreo)
    y ref = (inicio, largo) de la ventana (s, relativa al arranque del evento) donde se mide su nivel."""
    tipo = e['tipo']
    z = lambda n: np.zeros((n, 2))
    if tipo == 'golpe':
        fz = e['fuerza']
        d = {'suave': 1.5, 'medio': 2.4, 'grande': 3.4}[fz]
        t = tt(d)
        dec = {'suave': .22, 'medio': .4, 'grande': .6}[fz]
        f = tono.sub() + 42 * np.exp(-t / 0.11)
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / dec) * np.minimum(1, t / 0.003)
        cuerpo = filtro(ruido(d), hi=700) * np.exp(-t / 0.13)
        crack = filtro(ruido(d), lo=2500) * np.exp(-t / 0.018)
        cola = filtro(ruido(d), lo=1200, hi=7500) * np.exp(-t / {'suave': .3, 'medio': .7, 'grande': 1.1}[fz]) * (1 - np.exp(-t / 0.012))
        gH = {'suave': .5, 'medio': .8, 'grande': 1.0}[fz]
        H = st(cuerpo * .7 + crack * .45 * gH + cola * .45 * gH)
        S = st(sub * 1.3)
        W = st(cola * .5)
        if fz != 'suave':   # cola tonal: tónica y quinta, caen lento
            camp = campana(tono.hz(0, 3), d, .5) * .35 + campana(tono.hz(7, 3), d, .5) * .25
            W = W + st(camp * (.7 if fz == 'grande' else .45))
        A = z(len(t))
        if e.get('chispas'):
            g = glitter(min(2.2, d), 22 * e['chispas'], tono)
            A = alinear({'g': g}, len(t))['g'] * .6
        return dict(S=S, H=H, A=A, W=W), (0.0, 0.45)
    if tipo == 'riser':
        d = e['d']
        n = int(round(d * SR))
        t = np.arange(n) / SR
        k = t / d
        f0, f1 = tono.hz(0, 2), tono.hz(0, 5)
        f = f0 * (f1 / f0) ** (k ** 1.6)
        ph = 2 * np.pi * np.cumsum(f) / SR
        tono_s = filtro(np.sin(ph) + .45 * np.sin(2 * ph) + .22 * np.sin(3 * ph), hi=f1 * 3)
        tr = 1 + .28 * np.sin(2 * np.pi * (3 + 14 * k) * t)
        ruL, ruR = barrido_ruido(d, 500, 9000, ancho=.5, bandas=10), barrido_ruido(d, 500, 9000, ancho=.5, bandas=10)
        amp = k ** 2.2 * (1 - np.exp(-t / 0.06))
        amp[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))
        A = np.stack([(0.5 * tono_s + .9 * ruL) * amp * tr, (0.5 * tono_s + .9 * ruR) * amp * tr], 1)
        return dict(S=z(n), H=z(n), A=A, W=A * .35), (max(0.0, d - 1.0), min(1.0, d))
    if tipo == 'barrido':
        d, sube = e['d'], e['sube']
        f0, f1 = (300, 5500) if sube else (5500, 300)
        pk = .7 if sube else .3
        u = tt(d) / d
        env = np.where(u < pk, (u / pk) ** 1.6, ((1 - u) / (1 - pk)) ** 1.4)
        A = np.stack([barrido_ruido(d, f0, f1) * env, barrido_ruido(d, f0, f1) * env], 1)
        return dict(S=z(len(u)), H=z(len(u)), A=A, W=A * .3), (.3 * d, .4 * d)
    if tipo == 'aire':
        d = e['d']
        u = tt(d) / d
        env = np.sin(np.pi * u) ** 2
        A = np.stack([barrido_ruido(d, 700, 4000) * env, barrido_ruido(d, 700, 4000) * env], 1)
        return dict(S=z(len(u)), H=z(len(u)), A=A, W=A * .3), (.1 * d, .8 * d)
    if tipo == 'texto':
        d = 1.6
        x = pluck(tono.hz(0, 5), d, .12) * .8 + campana(tono.hz(7, 5), d, .3) * .25
        r = filtro(ruido(.12), lo=3000) * np.exp(-tt(.12) / .02)
        x[:len(r)] += r * .3
        A = st(x)
        return dict(S=z(len(x)), H=z(len(x)), A=A, W=A * .6), (0.0, .25)
    if tipo == 'contador':
        d = e['d']
        n = int(round((d + 0.4) * SR))
        A = np.zeros((n, 2))
        NT = 15
        for i in range(NT):
            u = (i + 1) / NT
            ti = d * (1 - (1 - u) ** (1 / 3))
            p = pluck(tono.escala(i, 5), .25, .05) * (.55 + .45 * u)
            i0 = int(ti * SR)
            A[i0:i0 + len(p)] += st(p, -.3 + .6 * u)[:max(0, n - i0)]
        return dict(S=z(n), H=z(n), A=A, W=A * .3), (0.0, d)
    if tipo == 'campana':
        g = e['grado']
        d = 2.6
        nota = [0, 7, 4 if tono.modo == 'mayor' else 3, 12, 7][g]
        x = campana(tono.hz(nota, 5), d) * .8 + campana(tono.hz(nota + 7, 5), d) * .5
        A = st(x)
        return dict(S=z(len(x)), H=z(len(x)), A=A, W=A * .8), (0.0, .35)
    if tipo == 'pluck':
        d = 1.2
        x = pluck(tono.escala(e['grado'], 5), d, .16) * 1.0 + campana(tono.escala(e['grado'], 6), d, .4) * .18
        A = st(x, -.5 + .2 * e['grado'])
        return dict(S=z(len(x)), H=z(len(x)), A=A, W=A * .5), (0.0, .2)
    if tipo == 'copa':
        d = 1.4
        n = int(round(d * SR))
        A = np.zeros((n, 2))
        for j in range(e['n']):
            f0 = e['f'] * rng.uniform(.96, 1.05) * (1 + .12 * j)
            c = np.zeros(n)
            t = np.arange(n) / SR
            for m, a, dec in [(1, 1, .55), (2.32, .6, .36), (4.25, .35, .22), (6.63, .2, .12)]:
                c += a * np.sin(2 * np.pi * f0 * m * t + rng.uniform(0, 6.28)) * np.exp(-t / dec)
            clic = filtro(ruido(.012), lo=4500) * np.exp(-tt(.012) / .003)
            c[:len(clic)] += clic * .8
            c *= np.minimum(1, t / 0.0015)
            i0 = int(j * rng.uniform(.006, .02) * SR)
            A[i0:] += st(c * (1 - .2 * j), rng.uniform(-.4, .4))[:n - i0]
        return dict(S=z(n), H=z(n), A=A, W=A * .55), (0.0, .15)
    if tipo == 'chispas':
        d = e['d']
        g = glitter(d, e['dens'], tono)
        return dict(S=z(len(g)), H=z(len(g)), A=g, W=g * .6), (0.0, d)
    if tipo == 'brillo':
        d = e['d']
        u = tt(d) / d
        env = np.minimum(1, u / .08) * np.exp(-u * 3.2)
        A = np.stack([filtro(ruido(d), lo=5000) * env, filtro(ruido(d), lo=5000) * env], 1) * .5
        camp = np.zeros(len(u))
        for gr in (0, 7, 12):
            camp += campana(tono.hz(gr, 4), d, .6) * .4
        A += st(camp)
        g = alinear({'g': glitter(min(2.4, d), 18, tono)}, len(A))['g']
        A += g * .7
        return dict(S=z(len(u)), H=z(len(u)), A=A, W=A * .7), (0.0, 1.0)
    if tipo == 'arpegio':
        d = 3.0
        n = int(round(d * SR))
        A = np.zeros((n, 2))
        for j, gr in enumerate(tono.tri + [12]):
            c = campana(tono.hz(gr, 5), 2.2) * .8
            c[:int(.4 * SR)] += pluck(tono.hz(gr, 6), .4, .06) * .35
            i0 = int(j * .07 * SR)
            A[i0:i0 + len(c)] += st(c, -.3 + .2 * j)[:max(0, n - i0)]
        g = glitter(1.6, 18, tono)
        A[:len(g)] += g[:n] * .6
        return dict(S=z(n), H=z(n), A=A, W=A * .9), (0.0, .5)
    if tipo == 'logo':
        d = 3.4
        x = campana(tono.hz(0, 4), d, .7) * .8 + campana(tono.hz(7, 4), d, .6) * .45 + campana(tono.hz(0, 6), d, 1.0) * .3
        A = st(x)
        return dict(S=z(len(x)), H=z(len(x)), A=A, W=A * 1.0), (0.0, .5)
    raise ValueError(tipo)


def reverb(x, rt=2.6):
    n_ir = int(rt * SR)
    t = np.arange(n_ir) / SR
    ir = rng.standard_normal(n_ir) * np.exp(-t / (rt / 5.2))
    ir = filtro(ir, lo=200, hi=8000, slope=2)
    ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    ir /= np.sqrt(np.sum(ir ** 2))
    size = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    return np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[:len(x)]


def trapecio(N, lineas, sube=0.06, baja=0.3):
    c = np.zeros(N, np.float32)
    for l in lineas:
        i0, i1, i2, i3 = [int(round(t * SR)) for t in (l['inicio'] - sube, l['inicio'], l['fin'], l['fin'] + baja)]
        seg = np.zeros(N, np.float32)
        s0 = max(0, i0)
        if i1 > s0:
            seg[s0:i1] = np.linspace((s0 - i0) / (i1 - i0) if s0 > i0 else 0, 1, i1 - s0, endpoint=False)
        seg[i1:i2] = 1
        e3 = min(N, i3)
        if e3 > i2:
            seg[i2:e3] = np.linspace(1, 0, e3 - i2, endpoint=False)
        c = np.maximum(c, seg)
    return c


def construir(cama, V, lineas, tono, informe=None):
    """cama: música ya con ducking (N×2); V: voces. Devuelve los efectos (N×2) con nivel relativo a la cama."""
    N = len(V)
    bus = {k: np.zeros((N, 2)) for k in 'SHAW'}
    mono = cama.mean(1)
    for e in EVENTOS:
        d_riser = e.get('d', 0) if e['tipo'] == 'riser' else 0.0
        t0 = e['t'] - d_riser
        partes, (r0, rl) = sintetizar(e, tono)
        L = max(len(v) for v in partes.values())
        partes = alinear(partes, L)
        seco = partes['S'] + partes['H'] + partes['A']
        a, b = int(r0 * SR), int((r0 + rl) * SR)
        r_sfx = MC.rms_db(seco[a:b].mean(1)) if b > a else -60.0
        ia, ib = int((t0 + r0) * SR), min(N, int((t0 + r0 + rl) * SR))
        r_mus = max(MC.rms_db(mono[ia:ib]) if ib > ia else -60.0, -27.0)
        objetivo = e['rel'] + r_mus
        # tope frente a la voz: ningún efecto pasa de la voz que suena en su ventana (sin contar el ducking posterior de −4/−5 dB);
        # los golpes grandes pueden llegar a su nivel, el resto queda 2.5 dB debajo
        ja, jb = int((t0 + r0) * SR), min(N, int((t0 + r0 + rl) * SR))
        r_voz = MC.rms_db(V[ja:jb].mean(1)) if jb > ja else -90.0
        if r_voz > -55.0:
            tope = r_voz + (0.5 if (e['tipo'] == 'golpe' and e.get('fuerza') == 'grande') else -2.5)
            objetivo = min(objetivo, tope)
        g = 10 ** ((objetivo - r_sfx) / 20)
        i0 = int(round(t0 * SR))
        for k, v in partes.items():
            s0, s1 = max(0, i0), min(N, i0 + L)
            if s1 > s0:
                bus[k][s0:s1] += v[s0 - i0:s1 - i0] * g
        if informe is not None:
            informe.append((e['tipo'], t0, e['t'], objetivo - r_mus, 20 * np.log10(g)))
    env = trapecio(N, lineas)[:, None]
    gA = 10 ** (-4.0 * env / 20)
    gH = 10 ** (-5.0 * env / 20)
    W = bus['W'] * gA
    W = np.stack([reverb(W[:, 0]), reverb(W[:, 1])], 1)
    return (bus['S'] + bus['H'] * gH + bus['A'] * gA + W * .9).astype(np.float32)


def mezclar(musica, voces, tabla, salida, video_in=None, video_out=None, solos=None):
    M0 = MC.cargar(musica)
    tono = estimar_tono(M0)
    print('tonalidad estimada de la música: %s' % tono)
    informe, guardado = [], {}

    def fn(cama, V, lineas):
        x = construir(cama, V, lineas, tono, informe)
        guardado['x'] = x
        return x

    MC.mezclar(musica, voces, tabla, salida, video_in, video_out, sfx_fn=fn)
    x = guardado['x']
    print('EFECTOS (tipo, arranque, golpe, nivel rel. a la música, ganancia dB):')
    for tipo, t0, t, rel, gdb in informe:
        print('  %-9s %7.2f s (golpe %7.2f)  rel %+5.1f dB  ganancia %+6.1f dB' % (tipo, t0, t, rel, gdb))
    print('efectos solos: pico %.1f dBFS, %.1f LUFS' % (20 * np.log10(np.abs(x).max()), MC.lufs(x)))
    if solos:
        MC.escribir(solos, x / (np.abs(x).max() + 1e-9) * 0.89)


def tabla_json(ruta):
    json.dump(EVENTOS, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%d eventos → %s' % (len(EVENTOS), ruta))


if __name__ == '__main__':
    if sys.argv[1] == 'tabla':
        tabla_json(sys.argv[2])
    else:
        mezclar(*sys.argv[2:])
