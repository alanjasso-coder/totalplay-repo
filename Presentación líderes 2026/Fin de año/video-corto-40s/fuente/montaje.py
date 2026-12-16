"""Montaje del upgrade cinematográfico de 60 s: clips de Flow + capa de gráficos transparente (overlay).

Uso (con el Python del entorno venv-logos, que tiene pillow y numpy):
  python montaje.py test <carpeta_overlay> <salida.png> t1,t2,...   hoja de contacto con la composición
  python montaje.py segmentos                                        imprime la tabla de segmentos
  python montaje.py build <carpeta_cuadros_overlay> <audio.wav> <salida.mp4> [desde] [hasta]
        compone 30 fps: fondo de los clips + overlay con alfa + grano, y lo codifica con el audio (60 s)
Los tiempos de salida son los de la v3 (66.5 s, 30 fps). Cada segmento: (inicio_salida, fin_salida, clip, inicio_en_clip, velocidad).
La velocidad es «segundos de clip por segundo de salida»; los clips vienen a 24 fps y se llevan a 30 con mezcla de cuadros.
"""
import glob, os, subprocess, sys, io
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.normpath(os.path.join(AQUI, '..', '..', 'paquete-flow-upgrade', 'entrada', 'clips'))
FFMPEG = '/opt/homebrew/bin/ffmpeg'

# (salida_ini, salida_fin, clip, inicio_en_clip, velocidad)   v3: 66.5 s (apertura 5 s, plazos 6 s, entregas 7.5 s)
SEGS = [
    (0.0, 5.0, 'C01_apertura', 0.0, 1.0),
    (5.0, 11.0, 'C02_catalogo', 0.5, 1.0),
    (11.0, 15.5, 'C03_tiendas', 0.5, 1.0),
    (15.5, 19.0, 'C04_titulo_cda9b63d', 3.2, 1.0),      # la toma sin texto (la otra trae «MÉXICO» a los 6 s)
    (18.4, 25.0, 'C05_taller', 0.0, 1.0),               # entra con disolvencia de 0.6 s sobre C04
    (25.0, 30.0, 'C06_crecimiento', 1.0, 1.0),
    (30.0, 35.0, 'C07_red-mapa', 0.5, 1.0),
    (35.0, 41.0, 'C08_plazos', 0.5, 1.0),
    (41.0, 46.0, 'C09_credito', 0.5, 1.0),
    (46.0, 50.5, 'C10_entregas', 0.3, 1.4),             # Shop y restaurantes: cámara entre regalos y luego la puerta
    (49.9, 53.5, 'C11_pedido', 3.4, 1.0),               # el total: entra con disolvencia de 0.6 s sobre C10
    (53.5, 60.5, 'C12_socios', 0.5, 1.0),
    (60.5, 66.5, 'C13_cierre', 2.0, 1.0),               # termina en la chispa central: cierra el bucle con C01
]
FADE_IN = {'C05_taller': 0.6, 'C11_pedido': 0.6}      # segundos de disolvencia al entrar


def ruta(nombre):
    m = sorted(glob.glob(os.path.join(CLIPS, nombre + '*_1080p.mp4')))
    if not m:
        raise FileNotFoundError(nombre)
    return m[0]


def cuadro_clip(nombre, ts):
    out = subprocess.check_output([FFMPEG, '-v', 'error', '-ss', f'{ts:.3f}', '-i', ruta(nombre), '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'])
    return Image.open(io.BytesIO(out)).convert('RGB')


def fondo(t):
    """Cuadro de fondo en el tiempo de salida t, con las disolvencias de entrada."""
    activos = [s for s in SEGS if s[0] <= t < s[1]]
    if not activos:
        activos = [SEGS[-1]]
    base = None
    for (a, b, n, s0, k) in activos:   # los segmentos están en orden: el último que entra queda encima
        im = cuadro_clip(n, s0 + (t - a) * k)
        fi = FADE_IN.get(n, 0)
        if base is None or fi == 0:
            base = im
        else:
            u = min(1.0, max(0.0, (t - a) / fi))
            base = Image.blend(base, im, u)
    return base


def componer(t, carpeta_ov):
    f = fondo(t)
    ov = os.path.join(carpeta_ov, f"t{t:g}".replace('.', '_') + '.png')
    if os.path.exists(ov):
        o = Image.open(ov).convert('RGBA').resize(f.size)
        f = Image.alpha_composite(f.convert('RGBA'), o).convert('RGB')
    return f


FPS = 30


def lector(nombre, ini, k, n, w, h):
    """Genera n cuadros RGB (np.uint8 h×w×3) del clip desde 'ini' con velocidad k, llevados a 30 fps con mezcla de cuadros."""
    dur_src = (n / FPS) * k + 1.0
    cmd = [FFMPEG, '-v', 'error', '-ss', f'{ini:.3f}', '-t', f'{dur_src:.3f}', '-i', ruta(nombre), '-an',
           '-vf', f'setpts=(PTS-STARTPTS)/{k},framerate=fps={FPS},scale={w}:{h}:flags=lanczos,format=rgb24',
           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=w * h * 3 * 4)
    tam = w * h * 3
    try:
        for _ in range(n):
            b = p.stdout.read(tam)
            if len(b) < tam:
                break
            yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    finally:
        p.kill()
        p.wait()


def construir(carpeta_ov, audio, salida, desde=0, hasta=None):
    if hasta is None:
        hasta = len(glob.glob(os.path.join(carpeta_ov, 'f[0-9][0-9][0-9][0-9].png')))
    total = hasta
    primero = Image.open(os.path.join(carpeta_ov, 'f0000.png'))
    w, h = primero.size
    gens = {}
    ultimo = {}
    enc = subprocess.Popen([FFMPEG, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-i', audio,
                            '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-g', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                            '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '256k',
                            '-t', str((hasta - desde) / FPS), '-map', '0:v', '-map', '1:a', salida], stdin=subprocess.PIPE)
    rng = np.random.default_rng(7)
    primero_cuadro = None
    if desde > 0:
        primero_cuadro = None
    for f in range(desde, hasta):
        t = f / FPS
        base = None
        for i, (a, b, n, s0, k) in enumerate(SEGS):
            if not (a <= t + 1e-6 < b):
                continue
            idx = int(round((t - a) * FPS))
            if i not in gens:
                gens[i] = lector(n, s0 + max(0, idx) / FPS * k, k, int(round((b - a) * FPS)) - idx, w, h)
                ultimo[i] = idx - 1
            while ultimo[i] < idx:
                try:
                    fr = next(gens[i])
                except StopIteration:
                    break
                ultimo[i] += 1
                gens[i + 1000] = fr   # último cuadro leído
            cuadro = gens.get(i + 1000)
            if cuadro is None:
                continue
            fi = FADE_IN.get(n, 0)
            if base is None or fi == 0:
                base = cuadro.astype(np.float32)
            else:
                u = min(1.0, max(0.0, (t - a) / fi))
                base = base * (1 - u) + cuadro.astype(np.float32) * u
        if base is None:
            base = np.zeros((h, w, 3), np.float32)
        ov = np.asarray(Image.open(os.path.join(carpeta_ov, f'f{f:04d}.png')).convert('RGBA'), dtype=np.float32)
        al = ov[:, :, 3:4] / 255.0
        out = base * (1 - al) + ov[:, :, :3] * al
        if f == 0:
            primero_cuadro = out.copy()
        if f >= total - 16 and primero_cuadro is not None:                # el último medio segundo se funde con el primer cuadro: el bucle cierra sin salto
            u = min(1.0, (f - (total - 16)) / 15.0)
            out = out * (1 - u) + primero_cuadro * u
        out += rng.normal(0, 2.0, (h, w, 1)).astype(np.float32)          # grano fino y parejo (unifica los 13 clips)
        enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
        if f % 100 == 0:
            print('cuadro', f, flush=True)
    enc.stdin.close()
    enc.wait()
    print('listo', salida)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'segmentos':
        for s in SEGS:
            print(s)
    elif cmd == 'build':
        construir(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 0, int(sys.argv[6]) if len(sys.argv) > 6 else None)
    elif cmd == 'test':
        carpeta, salida, ts = sys.argv[2], sys.argv[3], [float(x) for x in sys.argv[4].split(',')]
        cols = 3
        ims = []
        for t in ts:
            im = componer(float(f'{t:g}'), carpeta).resize((640, 360))
            ImageDraw.Draw(im).text((8, 6), f't = {t:g} s', fill=(255, 230, 120))
            ims.append(im)
        rows = (len(ims) + cols - 1) // cols
        hoja = Image.new('RGB', (640 * cols, 360 * rows))
        for i, im in enumerate(ims):
            hoja.paste(im, ((i % cols) * 640, (i // cols) * 360))
        hoja.save(salida)
        print(salida, hoja.size)

