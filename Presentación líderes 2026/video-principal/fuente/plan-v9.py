import json
B = 4*60/105.0
# Voz de ella (ella-v9.wav): cortes en sus pausas. Solo se alargan pausas en límites de oración o coma.
V = {  # id: (desde, hasta, texto)
 'b1':  (0.20, 4.90, 'Entre el trabajo y la casa, siempre me falta algo... hasta que encontré Totalplay Shop.'),
 'b2':  (5.33, 16.72, 'Busco lo que quiero y aparece al instante. Ahí encuentro ofertas de mis marcas favoritas, lo que ya tenía en mente, tiendas oficiales, mis series... ¡y hasta el súper en cuarenta y cinco minutos!'),
 'b3':  (17.10, 21.40, 'Y desde el celular, lo busco, lo comparo... ¡y lo compro en un clic!'),
 'b4':  (21.45, 23.40, 'Hoy ya la estamos estrenando en casa.'),
}
# Momentos dentro de los clips (segundos del archivo)
HASTA, SHOP = 3.11, 4.04
APARECE, ITEM = 6.38, [7.82, 10.08, 11.92, 13.35, 14.27]   # ofertas, en mente, tiendas, series, súper
CLIC = 21.05
dur = lambda k: V[k][1]-V[k][0]
# 1) Arranque: «hasta que» cae en el golpe de la música (logo); la laptop entra un compás después
v_b1 = 0.0
K1 = v_b1 + (HASTA - V['b1'][0]) - 0.15
K2 = K1 + B
v_b2 = K2 + 0.30
# 2) Celular: la frase «Y desde el celular, lo busco, lo comparo... ¡y lo compro en un clic!» va ENTERA, sin cortes
#    (v9.1: partida en comas se oía cortada). Su «clic» cae en el clic (K3); los celulares entran en el silencio previo.
K3 = K2 + 8*B
v_b3 = K3 - (CLIC - V['b3'][0])
clic = K3
g23 = v_b3 - (v_b2 + dur('b2'))
t3 = lambda x: v_b3 + (x - V['b3'][0])
K4 = K3 + B; K5 = K4 + 2*B; END = K5 + 5.8
v_b4 = K4 + 0.9
v_marca = K5 + 0.05 - 0.25
t2 = lambda x: v_b2 + (x - V['b2'][0])
it = [t2(x) for x in ITEM]; ap = t2(APARECE)
print(f'K1 golpe/logo {K1:.2f} · K2 laptop {K2:.2f} · clic {clic:.2f} (K3 {K3:.2f}) · familia {K4:.2f} · cierre {K5:.2f} · fin {END:.2f}')
print(f'silencio entre la laptop y el celular: {g23:.2f} s')
# 3) Tramos de imagen: (inicio real, fin real, [tramos internos])
S = [
 (0.0, K1, [(0.9, 5.0)]),                                   # auto → destello en «hasta que»
 (K1, K2, [(5.0, 6.9), (10.6, 11.15)]),                     # logo con «Totalplay Shop»
 (K2, ap, [(14.9, 16.75)]),                                 # buscador: las sugerencias salen en «aparece»
 (ap, it[0]-0.12, [(16.75, 18.95)]),
 (it[0]-0.12, it[1]-0.12, [(20.25, 22.9)]),                 # ofertas → espacio para marcas
 (it[1]-0.12, it[2]-0.12, [(24.15, 26.4)]),                 # lo que ya tenía en mente → patrocinados
 (it[2]-0.12, it[3]-0.12, [(28.85, 30.3)]),                 # tiendas oficiales
 (it[3]-0.12, it[4]-0.10, [(34.0, 35.2)]),                  # mis series → servicios
 (it[4]-0.10, v_b2+dur('b2')+0.55, [(37.9, 41.0)]),         # súper en 45 min → entrega
 (v_b2+dur('b2')+0.55, v_b3+0.05, [(42.0, 46.15)]),         # entran los celulares (sin voz)
 (v_b3+0.05, t3(18.79)-0.08, [(46.15, 48.9)]),              # «Y desde el celular, lo busco» → búsqueda con sugerencias
 (t3(18.79)-0.08, t3(19.92)-0.08, [(49.4, 51.0)]),          # «lo comparo» → producto patrocinado
 (t3(19.92)-0.08, K3, [(53.0, 54.33)]),                     # «¡y lo compro en un clic!» → ficha y clic
 (K3, K4, [(54.33, 56.35)]),                                # pausa y destello
 (K4, K5, [(56.35, 65.85)]),                                # familia
 (K5, END, [(65.85, 75.0)]),                                # cierre
]
segs=[]
for a,b,spans in S:
    L=sum(y-x for x,y in spans); k=L/(b-a); r=a
    for x,y in spans: segs.append([round(r,4),x,y,round(k,5)]); r+=(y-x)/k
    print(f'  {a:6.2f}–{b:6.2f} ({b-a:4.2f} s) ×{k:.2f}  {spans}')
voz=[('ella-v9.wav',)+V[k][:2]+(t,V[k][2]) for k,t in [('b1',v_b1),('b2',v_b2),('b3',v_b3),('b4',v_b4)]]
voz.append(('marca-v8.wav',0.25,5.18,v_marca+0.25,'Totalplay Shop. Más formas de descubrir. Todo lo que buscas, en un solo lugar.'))
musica=[(6.306-K1, 6.306+B), (17.734, 17.734+8*B), (49.734, 49.734+3*B), (65.734, 71.75)]
json.dump({'segs':segs,'end':round(END,3),'voz':voz,'musica':musica,'K':[K1,K2,K3,K4,K5],'clic':clic},open('plan.json','w'),ensure_ascii=False,indent=1)
