# Recorta y reduce las capturas del sitio publicado a las capas que usa animatic.html.
# Uso (desde fuente/): python3 preparar-assets.py <carpeta-de-capturas>
# Las capturas salen de capture.mjs y capture2.mjs (y desk-tall.png / mob-tall.png del reel de prueba).
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = sys.argv[1].rstrip('/') + '/'
O = 'assets/'

def save(im, name, w=None, q=88):
    if w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.convert('RGB').save(O + name, quality=q)

# Escritorio · home completa (CSS 0–5000 px, captura a 2x)
save(Image.open(S + 'desk-tall.png').crop((0, 0, 3840, 10000)), 'desk-home.jpg', w=2880)
# Móvil (capturas a 3x, se guardan a 2x)
save(Image.open(S + 'mob-tall.png'), 'mob-home.jpg', w=780)
save(Image.open(S + 'mob-menu.png'), 'mob-menu.jpg', w=780)
save(Image.open(S + 'mob-plp.png'), 'mob-plp.jpg', w=780)
save(Image.open(S + 'mob-pdp.png'), 'mob-pdp.jpg', w=780)
# Listado de escritorio: primera fila de productos (CSS x 565–1661, y 826–1223)
save(Image.open(S + 'desk-plp.png').crop((1130, 1652, 3322, 2446)), 'plp-row.jpg')
# Tercera tarjeta de esa fila, la que se destaca (CSS x 1121–1377, y 838–1211)
save(Image.open(S + 'desk-plp.png').crop((2242, 1676, 2754, 2422)), 'card-neo.jpg', q=92)
# Ficha de producto de escritorio (CSS x 40–1880, y 140–700)
save(Image.open(S + 'desk-pdp.png').crop((80, 280, 3760, 1400)), 'pdp.jpg')
