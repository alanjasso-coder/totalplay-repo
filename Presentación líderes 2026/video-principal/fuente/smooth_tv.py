# Convierte las rectas por fotograma en 4 esquinas suavizadas. Uso: python3 smooth_tv.py raw.json out.json
import sys, json
raw = json.load(open(sys.argv[1])); N = len(raw)
def polyfit(xs, ys, deg):
    # mínimos cuadrados por ecuaciones normales (grado ≤ 2)
    n = deg + 1
    A = [[sum(x ** (i + j) for x in xs) for j in range(n)] for i in range(n)]
    v = [sum(y * x ** i for x, y in zip(xs, ys)) for i in range(n)]
    for c in range(n):  # Gauss
        p = max(range(c, n), key=lambda r: abs(A[r][c])); A[c], A[p] = A[p], A[c]; v[c], v[p] = v[p], v[c]
        for r in range(n):
            if r != c:
                k = A[r][c] / A[c][c]; A[r] = [a - k * b for a, b in zip(A[r], A[c])]; v[r] -= k * v[c]
    return [v[i] / A[i][i] for i in range(n)]
ev = lambda c, x: sum(ci * x ** i for i, ci in enumerate(c))
def median(a): s = sorted(a); return s[len(s) // 2]
# 1) parámetros de cada recta en el tiempo; huecos y atípicos se rellenan con ajuste local
series = {}
for k in 'lrtb':
    for j in (0, 1):
        vals = [r[k][j] if r[k] and (k != 'l' or (r['nl'] > 100 and r[k][1] + r[k][0] * 250 > 8)) else None for r in raw]
        series[(k, j)] = vals
# extrapola la recta izquierda donde ya no se ve (cuadrática sobre los últimos 70 válidos)
for j in (0, 1):
    v = series[('l', j)]
    valid = [i for i, x in enumerate(v) if x is not None]
    last = valid[-1]
    pts = [i for i in valid if i > last - 70]
    c = polyfit(pts, [v[i] for i in pts], 2 if j == 1 else 1)
    for i in range(last + 1, N): v[i] = ev(c, i)
    print('izquierda visible hasta el fotograma', last + 1)
# 2) mediana móvil (5) para atípicos y regresión local cuadrática (±9)
def smooth(v, W=9):
    med = [median([x for x in v[max(0, i - 2):i + 3] if x is not None]) for i in range(N)]
    out = []
    for i in range(N):
        idx = list(range(max(0, i - W), min(N, i + W + 1)))
        c = polyfit([x - i for x in idx], [med[x] for x in idx], 2)
        out.append(c[0])
    return out
S = {key: smooth(v) for key, v in series.items()}
def inter(i, h, vv):
    a1, b1 = S[(h, 0)][i], S[(h, 1)][i]; a2, b2 = S[(vv, 0)][i], S[(vv, 1)][i]
    y = (a1 * b2 + b1) / (1 - a1 * a2); return [round(a2 * y + b2, 2), round(y, 2)]
corners = [inter(i, 't', 'l') + inter(i, 't', 'r') + inter(i, 'b', 'r') + inter(i, 'b', 'l') for i in range(N)]
json.dump(corners, open(sys.argv[2], 'w'))
for i in list(range(0, N, 30)) + [N - 1]: print(i + 1, corners[i])
