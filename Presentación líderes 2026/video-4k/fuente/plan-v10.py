import json
B = 4*60/105.0
# ── Voz de ella (ella-v9.wav). Cortes solo en pausas largas: entre oraciones (7.82), tras «en mente,» (11.92, 220 ms)
#    y tras «mis series…» (14.27, 160 ms). La frase del celular va entera.
V = {
 'b1':  (0.20, 4.90, 'Entre el trabajo y la casa, siempre me falta algo... hasta que encontré Totalplay Shop.'),
 'b2a': (5.33, 7.82, 'Busco lo que quiero y aparece al instante.'),
 'b2b': (7.82, 11.92, 'Ahí encuentro ofertas de mis marcas favoritas, lo que ya tenía en mente,'),
 'b2c': (11.92, 14.27, 'tiendas oficiales, mis series...'),
 'b2d': (14.27, 16.72, '¡y hasta el súper en cuarenta y cinco minutos!'),
 'b3':  (17.10, 21.40, 'Y desde el celular, lo busco, lo comparo... ¡y lo compro en un clic!'),
 'b4':  (21.45, 23.40, 'Hoy ya la estamos estrenando en casa.'),
}
dur = lambda k: V[k][1]-V[k][0]
HASTA, CLIC = 3.11, 21.05
K1 = (HASTA - V['b1'][0]) - 0.15
K2 = K1 + B
LAPLEN = 12.24 + 1.5*B            # la navegación de la laptop: v9.1 + 1.5 compases (+3.43 s)
L = 42.0 - LAPLEN                 # tiempo interno donde empieza la laptop (termina en 42.0, cuando entran los celulares)
# Voz dentro de la laptop (segundos locales desde que entra la laptop)
x1, x2, x3, x4 = 1.0, 0.95, 0.45, 0.45
a2a = 0.30 + x1
a2b = a2a + dur('b2a') + x2
a2c = a2b + dur('b2b') + x3
a2d = a2c + dur('b2c') + x4
fin_voz = a2d + dur('b2d')
w = { 'aparece': a2a + (6.38-5.33), 'ofertas': a2b + 0.75, 'mente': a2b + (10.08-7.82),
      'tiendas': a2c + (12.03-11.92), 'series': a2c + (13.35-11.92), 'super': a2d + 0.08 }
print('voz local:', {k: round(v,2) for k,v in w.items()}, 'fin de la voz', round(fin_voz,2), 'de', round(LAPLEN,2))
# Paradas (locales): cada espacio entra un poco antes de que ella lo nombre; entre paradas, scroll continuo de 0.5–0.6 s
st = {   # cada parada empieza 0.25 s antes de que ella la nombre y termina 0.75 s antes de la siguiente (scroll de 0.45 s)
 'hero':      (w['ofertas']-0.25, w['mente']-0.85),
 'patro':     (w['mente']-0.25, w['tiendas']-0.85),
 'tiendas':   (w['tiendas']-0.25, w['series']-0.85),
 'servicios': (w['series']-0.25, w['super']-0.85),
 'entrega':   (w['super']-0.25, LAPLEN-0.15),
}
for k,(a,b) in st.items(): print(f'  {k:10s} {a:5.2f}–{b:5.2f}')
g = lambda x: round(L + x, 3)     # local → interno
SCROLL = 0.55
lap = {
 'L': round(L,3), 'enter': [g(0), g(0.6)],
 'click': g(1.6), 'type0': g(1.75), 'ddin': g(1.75 + 3/7*0.85), 'hover': [g(2.9), g(3.85)], 'ddout': g(3.9), 'cap3': [g(1.5), g(4.3)],
 'stops': [
   {'t0': g(st['hero'][0]), 't1': g(st['hero'][1]), 'Y': 0, 'holes': [[0,144,1280,416]], 'tag': 'Espacio para marcas', 'ic': 'mega'},
   {'t0': g(st['patro'][0]), 't1': g(st['patro'][1]), 'Y': 1613, 'holes': [[26,1832,201,420],[436,1795,201,454]], 'tag': 'Espacios patrocinados', 'ic': 'spark'},
   {'t0': g(st['tiendas'][0]), 't1': g(st['tiendas'][1]), 'Y': 2122, 'holes': [[18,2306,1244,484]], 'tag': 'Tiendas oficiales y marcas', 'ic': 'store'},
   {'t0': g(st['servicios'][0]), 't1': g(st['servicios'][1]), 'Y': 2669, 'holes': [[0,2849,1280,282]], 'tag': 'Servicios', 'ic': 'tv'},
   {'t0': g(st['entrega'][0]), 't1': g(st['entrega'][1]), 'Y': 3586, 'holes': [[14,3770,1252,246]], 'tag': 'Entrega en 45 min', 'ic': 'bike'},
 ],
 'deskY': [[g(st['hero'][1]+0.05),0],[g(st['patro'][0]),1613],[g(st['patro'][1]+0.05),1613],[g(st['tiendas'][0]),2122],
           [g(st['tiendas'][1]+0.05),2122],[g(st['servicios'][0]),2669],[g(st['servicios'][1]+0.05),2669],[g(st['entrega'][0]),3586]],
 'sw0': g(st['patro'][0] + 0.45 - 4.0),
}
# Cámara: [tiempo interno, escala, x, y, Y del scroll, x e y en cuadro]
lap['cam'] = [
 [g(0.9), 1, None, None, 0, 960, 425], [g(1.5), 1.85, 700, 150, 0, 930, 345], [g(3.95), 1.9, 700, 150, 0, 930, 345],
 [g(st['hero'][0]-0.3), 1.06, 640, 380, 0, 960, 470], [g(st['hero'][1]), 1.09, 640, 380, 0, 960, 470],
 [g(st['patro'][0]), 1.55, 331, 2025, 1613, 820, 480], [g(st['patro'][1]), 1.6, 331, 2025, 1613, 820, 480],
 [g(st['tiendas'][0]), 1.17, 640, 2548, 2122, 930, 490], [g(st['tiendas'][1]), 1.19, 640, 2548, 2122, 930, 490],
 [g(st['servicios'][0]), 1.22, 640, 2990, 2669, 930, 520], [g(st['servicios'][1]), 1.25, 640, 2990, 2669, 930, 520],
 [g(st['entrega'][0]), 1.2, 640, 3892, 3586, 930, 500], [g(LAPLEN), 1.25, 640, 3892, 3586, 930, 500],
]
lap['cur'] = [
 {'a': g(0.75), 'b': g(3.95), 'Y': 0, 'path': [[g(0.8),[1150,330]],[g(1.5),[640,34]],[g(2.2),[640,34]],[g(2.85),[560,247]],[g(3.95),[560,247]]], 'clicks': [[g(1.6),640,34]]},
 {'a': g(st['tiendas'][0]+0.05), 'b': g(st['tiendas'][1]+0.05), 'Y': 2122, 'path': [[g(st['tiendas'][0]+0.1),[980,2560]],[g(st['tiendas'][0]+0.4),[1231,2334]],[g(st['tiendas'][1]+0.05),[1231,2334]]], 'clicks': [[g(st['tiendas'][0]+0.45),1231,2334]]},
 {'a': g(st['entrega'][0]+0.2), 'b': g(LAPLEN-0.3), 'Y': 3586, 'path': [[g(st['entrega'][0]+0.25),[980,3950]],[g(st['entrega'][0]+0.7),[1231,3797]],[g(LAPLEN-0.3),[1231,3797]]],
  'clicks': [[g(st['entrega'][0]+0.8),1231,3797],[g(st['entrega'][0]+1.8),1231,3797],[g(st['entrega'][0]+2.7),1231,3797]]},
]
e0 = st['entrega'][0]; t0 = st['tiendas'][0]
lap['slideTi'] = [[g(t0+0.5),0],[g(t0+0.95),-273]]
lap['slideEn'] = [[g(e0+0.85),0],[g(e0+1.35),-273],[g(e0+1.85),-273],[g(e0+2.35),-546],[g(e0+2.75),-546],[g(e0+3.25),-819]]
# ── Tramos reales → internos
K3 = K2 + 9.5*B                   # clic (medio compás extra: la música entra a su pausa justo en el clic)
v_b3 = K3 - (CLIC - V['b3'][0]); t3 = lambda x: v_b3 + (x - V['b3'][0])
K4 = K3 + B; K5 = K4 + 2*B; END = K5 + 5.8
S = [
 (0.0, K1, [(0.9, 5.0)]),
 (K1, K2, [(5.0, 6.9), (10.6, 11.15)]),
 (K2, K2+LAPLEN, [(L, 42.0)]),                              # laptop: navegación continua a velocidad real
 (K2+LAPLEN, v_b3+0.05, [(42.0, 46.15)]),
 (v_b3+0.05, t3(18.79)-0.08, [(46.15, 48.9)]),
 (t3(18.79)-0.08, t3(19.92)-0.08, [(49.4, 51.0)]),
 (t3(19.92)-0.08, K3, [(53.0, 54.33)]),
 (K3, K4, [(54.33, 56.35)]), (K4, K5, [(56.35, 65.85)]), (K5, END, [(65.85, 75.0)]),
]
segs=[]
for a,b,spans in S:
    Ls=sum(y-x for x,y in spans); k=Ls/(b-a); r=a
    for x,y in spans: segs.append([round(r,4),x,y,round(k,5)]); r+=(y-x)/k
    print(f'  {a:6.2f}–{b:6.2f} ({b-a:5.2f} s) ×{k:.2f}')
voz=[('ella-v9.wav',)+V['b1'][:2]+(0.0,V['b1'][2])]
for k,a in [('b2a',a2a),('b2b',a2b),('b2c',a2c),('b2d',a2d)]: voz.append(('ella-v9.wav',)+V[k][:2]+(K2+a,V[k][2]))
voz += [('ella-v9.wav',)+V['b3'][:2]+(v_b3,V['b3'][2]), ('ella-v9.wav',)+V['b4'][:2]+(K4+0.9,V['b4'][2]),
        ('marca-v8.wav',0.25,5.18,K5+0.05,'Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo lugar.')]
musica=[(6.306-K1, 6.306+B), (17.734, 17.734+9.5*B), (49.734, 49.734+3*B), (65.734, 71.75)]
print(f'K1 {K1:.2f} · laptop {K2:.2f}–{K2+LAPLEN:.2f} · clic {K3:.2f} · familia {K4:.2f} · cierre {K5:.2f} · fin {END:.2f}')
print(f'silencio entre la laptop y el celular: {v_b3-(K2+fin_voz):.2f} s')
json.dump({'segs':segs,'lap':lap,'end':round(END,3),'voz':voz,'musica':musica,'K':[K1,K2,K3,K4,K5]},open('plan.json','w'),ensure_ascii=False,indent=1)
