"""v8j · esquinas de la pantalla del teléfono de la mesa en los cuadros 826–945, escritas en tel_mesa_v8j.json = {'q':{cuadro:[[x,y]×4]}, 'ar':{cuadro:ρ}} (px de 1080p).
 · 840–925: máscara por color (mascara_pantalla) → 4 aristas más largas del contorno (esquinas_mascara); atípicos (>6 px de la mediana móvil de 7 cuadros) se interpolan.
 · 826–839: bajo la bruma del destello la máscara falla; se sigue la pantalla hacia atrás desde el cuadro 840 con ECC (homografía, cuadro a cuadro, dentro del cuadrilátero dilatado).
 · 926–945: la pantalla sale del cuadro; se usan los bordes visibles medidos en la v8d (tel_mesa_v8d.json ×1.5), con un cruce lineal en 920–925.
Todo se suaviza en el tiempo (σ 1.6 cuadros) y la proporción aparente (ar_centro) en log (σ 3)."""
import sys, os, json, numpy as np, cv2
sys.argv=[sys.argv[0]]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import componer_pantallas_v8j as C
corte=os.path.abspath(os.path.join(C.D,'..','corte-base','cine_v2_corte_base_720p.mp4'))
Dq={int(k):np.array(v,np.float32)*C.K for k,v in json.load(open(os.path.join(C.D,'tel_mesa_v8d.json')))['quads'].items()}
M={}; bad=[]
for f in range(840,926):
    base=C.grab(corte,f/C.FPS); m,fu=C.mascara_pantalla(base,(C.TELM[f]*C.K).astype(np.float32))
    e=C.esquinas_mascara(m) if (fu<=0.08 and m.sum()>255*50) else None
    if e is None and fu<=0.08 and m.sum()>255*50: e=C.esquinas_mascara_rectas(m)
    if e is None: bad.append(f); continue
    M[f]=e
print('máscara: cuadros con esquinas',len(M),'de 86; sin esquinas:',bad)
ks=sorted(M); A=np.array([M[k] for k in ks]); med=np.array([np.median(A[max(0,i-3):i+4],axis=0) for i in range(len(ks))])
ok=np.hypot(*(A-med).transpose(2,0,1)).max(1)<6.0; print('atípicos:',[ks[i] for i in range(len(ks)) if not ok[i]])
ks2=[k for k,o in zip(ks,ok) if o]; A2=A[ok]; fr=np.arange(840,926)
Qm={f:np.array([[np.interp(f,ks2,A2[:,c,d]) for d in range(2)] for c in range(4)],np.float32) for f in fr}
# ECC hacia atrás 839 → 826
def gray(f): return cv2.GaussianBlur(cv2.cvtColor(C.grab(corte,f/C.FPS),cv2.COLOR_RGB2GRAY),(0,0),1.0).astype(np.float32)
G={f:gray(f) for f in range(825,841)}; T={840:Qm[840]}
for f in range(839,825,-1):
    q=T[f+1]; x0,y0=np.maximum(q.min(0)-25,0).astype(int); x1,y1=np.minimum(q.max(0)+25,[1920,1080]).astype(int)
    tpl=G[f+1][y0:y1,x0:x1]; inp=G[f][y0:y1,x0:x1]; W=np.eye(3,dtype=np.float32)
    mk=np.zeros(tpl.shape,np.uint8); cv2.fillConvexPoly(mk,(q-np.array([x0,y0])).astype(np.int32),255); mk=cv2.dilate(mk,np.ones((15,15),np.uint8))
    cc,W=cv2.findTransformECC(tpl,inp,W,cv2.MOTION_HOMOGRAPHY,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),mk,5)
    pts=np.hstack([q-np.array([x0,y0]),np.ones((4,1),np.float32)])@W.T; T[f]=(pts[:,:2]/pts[:,2:3]+np.array([x0,y0])).astype(np.float32)
    if cc<0.95: print('aviso: ECC bajo en',f,round(float(cc),3))
# armar secuencia 826–945
Q={}
for f in range(826,840): Q[f]=T[f]
for f in range(840,926): Q[f]=Qm[f]
for f in range(920,926): w=(f-920+1)/7.0; Q[f]=(1-w)*Qm[f]+w*Dq[f]
for f in range(926,946): Q[f]=Dq[f]
fr=np.arange(826,946); I=np.array([Q[f] for f in fr])
g=np.exp(-0.5*(np.arange(-6,7)/1.6)**2); g/=g.sum()
S_=np.stack([[np.convolve(np.pad(I[:,c,d],6,mode='edge'),g,mode='valid') for d in range(2)] for c in range(4)]).transpose(2,0,1)
ar=np.array([C.ar_centro(S_[i]) for i in range(len(fr))]); g2=np.exp(-0.5*(np.arange(-9,10)/3.0)**2); g2/=g2.sum()
ars=np.exp(np.convolve(np.pad(np.log(ar),9,mode='edge'),g2,mode='valid'))
json.dump({'q':{int(f):S_[i].round(2).tolist() for i,f in enumerate(fr)},'ar':{int(f):float(ars[i]) for i,f in enumerate(fr)}},open(os.path.join(C.D,'tel_mesa_v8j.json'),'w'))
print('rango',fr[0],fr[-1],'ar min/max %.2f %.2f'%(ars.min(),ars.max()),'; salto máx entre cuadros %.1f px'%np.hypot(*(S_[1:]-S_[:-1]).transpose(2,0,1)).max())
print('ar en 826/832/840/860/900/930:',[round(float(ars[f-826]),2) for f in (826,832,840,860,900,930)])
