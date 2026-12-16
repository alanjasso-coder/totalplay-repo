import json
B = 4*60/105.0
# Secciones: nombre, compases, tramos internos (con saltos = cortes en el compás)
SECC = [
 ('auto',          1.5, [(0.9, 5.25)]),
 ('logo',          1.0, [(5.25, 6.9), (10.6, 11.15)]),
 ('buscador',      1.5, [(14.9, 18.9)]),
 ('marcas',        1.0, [(18.9, 22.3)]),
 ('patrocinados',  1.5, [(23.6, 27.0)]),
 ('tiendas',       1.0, [(28.3, 30.6)]),
 ('servicios',     1.0, [(33.45, 35.75)]),
 ('entrega',       1.5, [(37.35, 40.6)]),
 ('celulares',     1.0, [(42.0, 45.8)]),
 ('busqueda movil',1.5, [(45.8, 49.3)]),
 ('listado',       1.0, [(49.3, 51.9)]),
 ('ficha',         1.0, [(51.9, 54.33)]),
 ('clic y pausa',  1.0, [(54.33, 56.35)]),
 ('familia',       2.0, [(56.35, 65.85)]),
 ('cierre',        None,[(65.85, 75.0)]),
]
END = 45.8
segs=[]; r=0.0; marks=[]
for name, bars, spans in SECC:
    L = sum(b-a for a,b in spans)
    dur = (END - r) if bars is None else bars*B
    k = L/dur
    marks.append((name, round(r,3), round(dur,3), round(k,3)))
    for a,b in spans:
        segs.append([round(r,4), a, b, round(k,5)]); r += (b-a)/k
for m in marks: print(f'{m[0]:15s} entra {m[1]:6.2f} dura {m[2]:5.2f} s  velocidad ×{m[3]}')
print('total', round(r,3))
json.dump({'segs':segs,'marks':marks,'end':END},open('plan.json','w'),indent=1)
