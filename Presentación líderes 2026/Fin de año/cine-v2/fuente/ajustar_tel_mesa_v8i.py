"""v8i · esquinas de la pantalla del teléfono de la mesa a partir de la máscara medida por color (cuadros 832–940).
Por cada cuadro: máscara (mascara_pantalla sobre el corte base) → cuatro esquinas por rectas ajustadas (esquinas_mascara) → se descartan atípicos (mediana móvil) → suavizado gaussiano en el tiempo →
proporción aparente en el centro (ar_centro) suavizada en log. Escribe tel_mesa_v8i.json = {'q':{cuadro:[[x,y]×4]}, 'ar':{cuadro:ρ}} en px de 1080p."""
import sys, os, json, numpy as np, cv2
sys.argv=[sys.argv[0]]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import componer_pantallas_v8i as C
corte=os.path.abspath(os.path.join(C.D,'..','corte-base','cine_v2_corte_base_720p.mp4'))
F0,F1=832,946
Q={}; bad=[]
for f in range(F0,F1):
    base=C.grab(corte,f/C.FPS); seed=(C.TELM[f]*C.K).astype(np.float32) if f in C.TELM else None
    if seed is None: bad.append(f); continue
    sal=f>=934; m,fuera=C.mascara_pantalla(base,seed,dil=(9 if sal else 51))
    if (fuera>0.08 and not sal) or m.sum()<255*50: bad.append(f); continue
    e=C.esquinas_mascara(m)
    if e is None: bad.append(f); continue
    Q[f]=e
print('cuadros con esquinas',len(Q),'de',F1-F0,'; sin esquinas:',bad)
ks=sorted(Q); A=np.array([Q[k] for k in ks])                      # (n,4,2)
# atípicos: distancia a la mediana móvil de 7 cuadros
med=np.array([np.median(A[max(0,i-3):i+4],axis=0) for i in range(len(ks))])
dev=np.hypot(*(A-med).transpose(2,0,1)).max(1); ok=dev<6.0
print('atípicos (>6 px):',[ks[i] for i in range(len(ks)) if not ok[i]])
ks2=[k for k,o in zip(ks,ok) if o]; A2=A[ok]
# interpolar a todos los cuadros y suavizar (σ 1.6 cuadros)
fr=np.arange(ks2[0],ks2[-1]+1); I=np.stack([[np.interp(fr,ks2,A2[:,c,d]) for d in range(2)] for c in range(4)]).transpose(2,0,1)   # (n,4,2)
g=np.exp(-0.5*(np.arange(-6,7)/1.6)**2); g/=g.sum()
S=np.stack([[np.convolve(np.pad(I[:,c,d],6,mode='edge'),g,mode='valid') for d in range(2)] for c in range(4)]).transpose(2,0,1)
ar=np.array([C.ar_centro(S[i]) for i in range(len(fr))]); g2=np.exp(-0.5*(np.arange(-9,10)/3.0)**2); g2/=g2.sum()
ars=np.exp(np.convolve(np.pad(np.log(ar),9,mode='edge'),g2,mode='valid'))
json.dump({'q':{int(f):S[i].round(2).tolist() for i,f in enumerate(fr)},'ar':{int(f):float(ars[i]) for i,f in enumerate(fr)}},open(os.path.join(C.D,'tel_mesa_v8i.json'),'w'))
print('rango',fr[0],fr[-1],'ar min/max %.2f %.2f'%(ars.min(),ars.max()))
print('salto máx entre cuadros (px):',float(np.hypot(*(S[1:]-S[:-1]).transpose(2,0,1)).max()))
