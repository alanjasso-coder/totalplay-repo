import json
BAR = 4*60/105.0
CLICK_I, CLICK_TARGET = 54.33, 50.63 - 3*BAR   # el clic cae donde la música ya recortada tiene su pausa
def segs(rh, r13, r19, rf, trim_end):
    S = [(0,11.2,1.0),
         (14.9,16.45,1.0),(16.45,17.3,1.0),(17.3,19.9,rh),(19.9,23.15,rh),(23.15,23.85,1.0),(23.85,27.95,rh),
         (27.95,28.55,1.0),(28.55,33.1,rh),(33.1,33.7,1.0),(33.7,37.0,rh),(37.0,37.6,1.0),(37.6,42.0,r13),
         (42.0,43.35,1.0),(43.35,46.15,rh),(46.15,48.15,1.0),(48.15,49.25,rh),(49.25,49.95,1.0),(49.95,53.0,r19),
         (53.0,56.25,1.0),(56.25,65.85,rf),(65.85,73.9,1.0),(73.9+trim_end,75.0,1.0)]
    out=[]; r=0.0
    for a,b,k in S: out.append([round(r,4),a,b,k]); r+=(b-a)/k
    return out, r
def i2r(S,i):
    for r0,a,b,k in S:
        if a<=i<=b: return r0+(i-a)/k
    raise ValueError(i)
# resolver rh para que el clic caiga en CLICK_TARGET
r13, r19 = 1.2, 1.3
lo, hi = 1.0, 2.0
for _ in range(60):
    rh=(lo+hi)/2; S,_=segs(rh,r13,r19,1.5,0.4)
    if i2r(S,CLICK_I) > CLICK_TARGET: lo=rh
    else: hi=rh
# resolver la familia para que el total sea 60.0
trim=0.4; lo,hi=1.0,3.0
for _ in range(60):
    rf=(lo+hi)/2; S,T=segs(rh,r13,r19,rf,trim)
    if T>60.0: lo=rf
    else: hi=rf
S,T=segs(rh,r13,r19,rf,trim)
print(f'velocidad de las paradas ×{rh:.3f} · entrega ×{r13} · listado ×{r19} · familia ×{rf:.3f} · total {T:.3f} s · clic {i2r(S,CLICK_I):.3f}')
V=[('01',0.6,4.48,5.3),('02',6.4,2.48,9.0),('03',9.05,1.97,11.15),('04',16.0,2.59,19.9),('05',20.0,2.37,23.15),('06',24.2,2.23,27.95),
   ('07',29.0,2.18,33.1),('08',34.1,1.72,37.0),('09',38.0,3.29,42.0),('10',43.4,1.60,46.4),('11',46.4,1.25,49.25),('12',50.45,1.93,53.0),
   ('13',53.85,0.54,54.45),('14',61.0,2.46,65.85),('15a',65.7,1.76,67.8),('15b',67.8,2.16,70.4),('15c',70.4,3.37,74.35)]
place={}
for n,i,d,dead in V:
    r=i2r(S,i); lim=i2r(S,dead); ok='OK' if r+d<=lim+0.02 else f'SE PASA {r+d-lim:.2f}'
    place[n]=round(r,3); print(f'{n:4s} entra {r:6.2f} termina {r+d:6.2f} límite {lim:6.2f} {ok}')
for lbl,i in [('logo',5.5),('laptop',15.0),('celulares',42.15),('familia (destello)',56.35),('logo final',65.85),('«Más formas»',67.75),('«Todo lo que buscas»',70.35),('firma',72.6),('fundido',74.35)]:
    print(f'{lbl:22s} {i2r(S,i):6.2f}')
json.dump({'segs':S,'total':T,'voz':place},open('plan.json','w'),indent=1)
