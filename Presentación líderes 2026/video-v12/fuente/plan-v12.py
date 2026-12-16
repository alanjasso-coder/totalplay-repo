# Plan de la v12 (~50 s): la imagen sigue a la voz nueva de ella (ella-v12.wav, oraciones con su punto).
# Auto y logo idénticos a la v10. La voz solo se corta en puntos, dentro de silencios de 0.4–0.8 s.
import json
B = 4*60/105.0
B1 = (0.20, 4.90, 'ella-v9.wav', 'Entre el trabajo y la casa, siempre me falta algo... hasta que encontré Totalplay Shop.')
V = {  # ella-v12.wav: (desde, hasta, texto)
 'L1': (0.22, 3.20, 'Busco lo que quiero... y aparece al instante.'),
 'L2': (3.60, 5.75, 'Encuentro ofertas de mis marcas favoritas.'),
 'L3': (6.30, 7.60, 'Lo que ya tenía en mente.'),
 'L4': (8.15, 9.75, 'Las tiendas oficiales que conozco.'),
 'L5': (10.12, 11.50, 'Mis series favoritas.'),
 'L6': (11.94, 14.40, '¡Y hasta el súper, en cuarenta y cinco minutos!'),
 'L7a': (14.98, 16.95, 'Y desde mi celular, lo busco.'),
 'L7b': (17.20, 17.95, 'Lo comparo.'),
 'L7c': (18.30, 19.65, '¡Y lo compro en un clic!'),
 'L8': (20.08, 21.75, 'Hoy ya la estamos estrenando en casa.'),
}
d = lambda k: V[k][1]-V[k][0]
APARECE = 1.85 - V['L1'][0]; BUSCO = 16.43 - V['L7a'][0]; CLIC = 19.30 - V['L7c'][0]
K1 = (3.11 - B1[0]) - 0.15; K2 = K1 + B              # igual que la v10
# ── Laptop (segundos locales desde que entra): pausas entre oraciones, para que cada espacio dure ~2.3 s
g = {'L1': 1.05, 'L2': 0.35, 'L3': 0.85, 'L4': 0.70, 'L5': 0.85}   # tras «al instante»: tiempo para que la cámara se aleje del buscador
TAIL = 1.2                                            # Entrega sigue con su carrusel tras «minutos»
def lap_times(extra=0.0, tail=0.0):
    t = {'L1': 1.30}; order = ['L1','L2','L3','L4','L5','L6']
    for a,b in zip(order, order[1:]):
        t[b] = t[a] + d(a) + min(1.05, g[a] + (extra/4 if a!='L1' else 0))
    return t, t['L6'] + d('L6') + TAIL + tail
# ── Celular: «Y desde mi celular» entra 1 s después de que aparecen los celulares; pausas en los puntos
gb, gc, LEAD = 0.75, 0.75, 1.0
def k3_nat(extra=0.0):
    t, LAPLEN = lap_times(extra)
    v7a = K2 + LAPLEN + LEAD
    return v7a + d('L7a') + gb + d('L7b') + gc + CLIC, t, LAPLEN
k3n, _, _ = k3_nat()
nb = (k3n - K2)/B
NB = 11.5                                             # 11.5 compases entre la laptop y el clic: el video dura 49.6 s
slack = K2 + NB*B - k3n
# reparto: pausas entre oraciones de la laptop (máx. 1.05 s cada una), carrusel de Entrega, entrada de los celulares y las dos pausas del celular
t0_, l0_ = lap_times(0.0)
t1_, l1_ = lap_times(slack*0.40)
used_gaps = l1_ - l0_
tail = slack*0.25; LEAD += slack*0.15
rest = slack - used_gaps - tail - slack*0.15
gb += rest/2; gc += rest/2
t, LAPLEN = lap_times(slack*0.40, tail)
v7a = K2 + LAPLEN + LEAD; v7b = v7a + d('L7a') + gb; v7c = v7b + d('L7b') + gc
K3 = v7c + CLIC
assert abs(K3 - (K2 + NB*B)) < 1e-6, (K3, K2+NB*B)
K4 = K3 + B; K5 = K4 + 3.5*B; END = K5 + 3.5*B
print(f'compases laptop+celular {NB} · K1 {K1:.2f} · laptop {K2:.2f}–{K2+LAPLEN:.2f} ({LAPLEN:.2f} s) · clic {K3:.2f} · familia {K4:.2f} · cierre {K5:.2f} · fin {END:.2f}')
print('pausas laptop', {k: round(t[o]-t[k]-d(k),2) for k,o in zip(['L1','L2','L3','L4','L5'],['L2','L3','L4','L5','L6'])}, '· cola de Entrega', round(TAIL+tail,2), '· celular', round(gb,2), round(gc,2), '· entrada', round(LEAD,2))
# ── Laptop: tiempos internos (navegación continua a velocidad real; termina en 42.0)
L = 42.0 - LAPLEN; G = lambda x: round(L + x, 3)
ap = t['L1'] + APARECE
type0 = ap - 3/7*0.85 - 0.05; click = type0 - 0.15; ddout = t['L1'] + d('L1') + 0.25
st = {'hero': t['L2'], 'patro': t['L3'], 'tiendas': t['L4'], 'servicios': t['L5'], 'entrega': t['L6']}
names = ['hero','patro','tiendas','servicios','entrega']
S0 = {k: st[k]-0.25 for k in names}; S0['hero'] = st['hero'] + 0.15   # el banner se ilumina ya empezada la frase: la cámara tiene 0.75 s para alejarse
S1 = {names[i]: S0[names[i+1]]-0.6 for i in range(4)}; S1['entrega'] = LAPLEN-0.15
for k in names: print(f'  {k:10s} {S0[k]:5.2f}–{S1[k]:5.2f} ({S1[k]-S0[k]:.2f} s)')
holes = {'hero': [[0,144,1280,416]], 'patro': [[26,1832,201,420],[436,1795,201,454]], 'tiendas': [[18,2306,1244,484]], 'servicios': [[0,2849,1280,282]], 'entrega': [[14,3770,1252,246]]}
Ys = {'hero': 0, 'patro': 1613, 'tiendas': 2122, 'servicios': 2669, 'entrega': 3586}
tags = {'hero': ('Espacio para marcas','mega'), 'patro': ('Espacios patrocinados','spark'), 'tiendas': ('Tiendas oficiales y marcas','store'), 'servicios': ('Servicios','tv'), 'entrega': ('Entrega en 45 min','bike')}
lap = {'L': round(L,3), 'enter': [G(0), G(0.6)], 'click': G(click), 'type0': G(type0), 'ddin': G(type0 + 3/7*0.85),
       'hover': [G(type0+1.15), G(ddout-0.05)], 'ddout': G(ddout), 'cap3': [G(click-0.1), G(ddout+0.4)],
       'sw0': G(S0['patro'] + 0.45 - 4.0)}
lap['stops'] = [{'t0': G(S0[k]), 't1': G(S1[k]), 'Y': Ys[k], 'holes': holes[k], 'tag': tags[k][0], 'ic': tags[k][1]} for k in names]
dy = [[G(S1['hero']+0.05), 0]]
for a,b in zip(names, names[1:]):
    if a!='hero': dy.append([G(S1[a]+0.05), Ys[a]])
    dy.append([G(S0[b]), Ys[b]])
lap['deskY'] = dy
cam = {'hero': (1.06,1.10,640,380,960,470), 'patro': (1.55,1.6,331,2025,820,480), 'tiendas': (1.17,1.21,640,2548,930,490), 'servicios': (1.22,1.26,640,2990,930,520), 'entrega': (1.2,1.25,640,3892,930,500)}
lap['cam'] = [[G(0.9),1,None,None,0,960,425],[G(1.5),1.85,700,150,0,930,345],[G(ddout-0.1),1.9,700,150,0,930,345]]
for k in names:
    s0,s1,x,y,px,py = cam[k]
    lap['cam'].append([G(S0[k]-(0.3 if k=='hero' else 0)), s0, x, y, Ys[k], px, py]); lap['cam'].append([G(S1[k]), s1, x, y, Ys[k], px, py])
lap['cur'] = [
 {'a': G(0.75), 'b': G(ddout-0.05), 'Y': 0, 'path': [[G(0.8),[1150,330]],[G(1.5),[640,34]],[G(type0+0.45),[640,34]],[G(type0+1.1),[560,247]],[G(ddout-0.05),[560,247]]], 'clicks': [[G(click),640,34]]},
 {'a': G(S0['tiendas']+0.05), 'b': G(S1['tiendas']+0.05), 'Y': 2122, 'path': [[G(S0['tiendas']+0.1),[980,2560]],[G(S0['tiendas']+0.45),[1231,2334]],[G(S1['tiendas']+0.05),[1231,2334]]], 'clicks': [[G(S0['tiendas']+0.55),1231,2334]]},
 {'a': G(S0['entrega']+0.2), 'b': G(LAPLEN-0.3), 'Y': 3586, 'path': [[G(S0['entrega']+0.25),[980,3950]],[G(S0['entrega']+0.7),[1231,3797]],[G(LAPLEN-0.3),[1231,3797]]],
  'clicks': [[G(S0['entrega']+0.8),1231,3797],[G(S0['entrega']+1.8),1231,3797],[G(S0['entrega']+2.8),1231,3797]]},
]
lap['slideTi'] = [[G(S0['tiendas']+0.6),0],[G(S0['tiendas']+1.1),-273]]
e0 = S0['entrega']
lap['slideEn'] = [[G(e0+0.85),0],[G(e0+1.35),-273],[G(e0+1.85),-273],[G(e0+2.35),-546],[G(e0+2.85),-546],[G(e0+3.35),-819]]
# ── Tramos reales → internos
sb = v7a + BUSCO - 0.45
S = [
 (0.0, K1, [(0.9, 5.0)]), (K1, K2, [(5.0, 6.9), (10.6, 11.15)]),
 (K2, K2+LAPLEN, [(L, 42.0)]),
 (K2+LAPLEN, sb, [(42.0, 46.15)]),                      # entran los celulares y scroll
 (sb, v7b-0.08, [(46.15, 48.9)]),                       # «lo busco» → búsqueda con sugerencias
 (v7b-0.08, v7c-0.08, [(49.4, 51.0)]),                  # «Lo comparo» → producto patrocinado
 (v7c-0.08, K3, [(53.0, 54.33)]),                       # «¡Y lo compro en un clic!» → ficha y clic
 (K3, K4, [(54.33, 56.35)]), (K4, K5, [(56.35, 65.85)]), (K5, END, [(65.85, 75.0)]),
]
segs=[]
for a,b,spans in S:
    Ls=sum(y-x for x,y in spans); k=Ls/(b-a); r=a
    for x,y in spans: segs.append([round(r,4),x,y,round(k,5)]); r+=(y-x)/k
    print(f'  {a:6.2f}–{b:6.2f} ({b-a:5.2f} s) ×{k:.2f}')
voz=[(B1[2],B1[0],B1[1],0.0,B1[3])]
for k in ['L1','L2','L3','L4','L5','L6']: voz.append(('ella-v12.wav',V[k][0],V[k][1],K2+t[k],V[k][2]))
voz += [('ella-v12.wav',)+V['L7a'][:2]+(v7a,V['L7a'][2]), ('ella-v12.wav',)+V['L7b'][:2]+(v7b,V['L7b'][2]), ('ella-v12.wav',)+V['L7c'][:2]+(v7c,V['L7c'][2]),
        ('ella-v12.wav',)+V['L8'][:2]+(K4+1.3,V['L8'][2]), ('marca-v12.wav',0.25,6.45,K5+0.05,'Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo lugar.')]
musica=[(6.306-K1, 6.306+B), (17.734, 17.734+NB*B), (49.734, 49.734+4.5*B), (64.592, 71.75)]   # pausa 1 + familia 3.5 compases; el cierre entra en el tiempo 3, igual que la familia termina
rc = 9.15/(END-K5)
close = {'cap6a': round(65.85 + 1.40*rc - 14, 3), 'cap6b': round(65.85 + 3.55*rc - 14, 3), 'sign': round(65.85 + 5.9*rc - 14, 3)}
json.dump({'segs':segs,'lap':lap,'end':round(END,3),'voz':voz,'musica':musica,'K':[K1,K2,K3,K4,K5],'close':close},open('plan.json','w'),ensure_ascii=False,indent=1)
