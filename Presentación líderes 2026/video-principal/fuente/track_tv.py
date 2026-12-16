# Sigue las 4 esquinas de la pantalla de la TV en los fotogramas de la familia (m2d).
# Uso: python3 track_tv.py <carpeta_fotogramas> <n> <salida.json>
import sys, json
from PIL import Image
src, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
def scan(get, start, stop, step):
    """Avanza desde dentro de la pantalla hacia fuera; devuelve la posición (media) del borde interior."""
    hist = []
    p = start
    while (p - stop) * step < 0:
        v = get(p)
        if len(hist) >= 6:
            ref = sum(hist[-6:]) / 6
            if v < 110 and v < .5 * ref:
                # cruce a medio camino entre ref y el mínimo del valle
                q, mn = p, v
                while abs(q - p) < 5 and (q + step - stop) * step < 0 and get(q + step) <= mn: q += step; mn = get(q)
                half = (ref + mn) / 2
                prev = get(p - step)
                # interpolación lineal del cruce entre p-step y p
                k = (prev - half) / max(prev - v, 1e-6)
                return p - step + step * min(max(k, 0), 1)
        hist.append(v); p += step
    return None
def fit(points, horiz):
    if len(points) < 10: return None
    for _ in range(4):
        n = len(points)
        xs = [p[0] if horiz else p[1] for p in points]; ys = [p[1] if horiz else p[0] for p in points]
        mx, my = sum(xs) / n, sum(ys) / n
        sxx = sum((x - mx) ** 2 for x in xs) or 1e-9
        a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx; b = my - a * mx
        res = sorted(abs(y - (a * x + b)) for x, y in zip(xs, ys))
        tol = max(1.2, 2.5 * res[len(res) // 2])
        keep = [p for p in points if abs((p[1] if horiz else p[0]) - (a * (p[0] if horiz else p[1]) + b)) < tol]
        if len(keep) == len(points) or len(keep) < 10: break
        points = keep
    return [a, b, len(points)]
res = []
L, R, T, B = 168, 645, 40, 420
for f in range(1, N + 1):
    im = Image.open(f'{src}/f{f:04d}.jpg').convert('RGB'); W, H = im.size; px = im.load()
    cx, cy = int((max(L, 0) + R) / 2), int((max(T, 8) + B) / 2)
    hgt, wid = B - max(T, 8), R - max(L, 0)
    lp, rp, tp, bp = [], [], [], []
    for y in range(int(max(T, 8) + .15 * hgt), int(B - .15 * hgt), 2):
        g = lambda x: max(px[x, y])
        x = scan(g, cx, 1, -1);  lp.append((x, y)) if x is not None else None
        x = scan(g, cx, W - 2, 1); rp.append((x, y)) if x is not None else None
    for x in range(int(max(L, 0) + .15 * wid), int(R - .15 * wid), 2):
        g = lambda y: max(px[x, y])
        y = scan(g, cy, 7, -1);  tp.append((x, y)) if y is not None else None
        y = scan(g, cy, H - 2, 1); bp.append((x, y)) if y is not None else None
    lf, rf, tf, bf = fit(lp, False), fit(rp, False), fit(tp, True), fit(bp, True)
    res.append({'f': f, 'l': lf, 'r': rf, 't': tf, 'b': bf, 'nl': len(lp), 'nt': len(tp)})
    if rf and bf:
        R = rf[0] * cy + rf[1]; B = bf[0] * cx + bf[1]
        if lf: L = lf[0] * cy + lf[1]
        else: L = -100
        if tf: T = tf[0] * cx + tf[1]
json.dump(res, open(out, 'w'))
for r in res[::20] + [res[-1]]:
    print(r['f'], r['nl'], r['nt'], *[None if r[k] is None else (round(r[k][0], 4), round(r[k][1], 1), r[k][2]) for k in 'lrtb'])
