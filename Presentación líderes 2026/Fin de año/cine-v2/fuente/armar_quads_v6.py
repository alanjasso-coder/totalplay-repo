"""Cine v2 · cuadriláteros v6. Parte de quads_cine_v2.json (v5, no se toca) y escribe quads_cine_v2_v6.json con:
 · laptop 1009–1387 (42.0–57.8 s): lados reajustados al borde interior del bisel (el seguimiento por flujo óptico se quedaba corto ~40–60 px por la derecha en 53–57.8 s)
 · laptop, tableta, tel_mesa, tab_peq: extensión hacia atrás desde 35.8 hasta 34.4 s (la mesa asoma de un destello; ahí se veían los óvalos vacíos)
 · lap_b4: extensión hacia atrás hasta 57.5 s (disolvencia B3→B4, dos laptops a la vez) y lados reajustados desde 58.1 s
 · telefono: máscara de la pantalla clara (62.6–64.4 s), que sustituye al flujo óptico que se desviaba
Se ejecuta después de armar_quads.py y armar_quads2.py."""
import sys, os, json, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'rastreo'))
from trk2 import frames, cands, iou, FPS, W, H
from trk3 import track
Q={k:{int(f):np.array(v,np.float64) for f,v in T.items()} for k,T in json.load(open(os.path.join(D,'quads_cine_v2.json'))).items()}
def inter(l1,l2):
    (p1,d1),(p2,d2)=l1,l2; A=np.array([d1,-d2]).T; s=np.linalg.solve(A,p2-p1); return p1+s[0]*d1
def refine_edges(a,q0,inside=34,outside=50,thr=30,n=11):
    """ajusta cada lado de una pantalla al borde interior del bisel (primer valor < thr yendo hacia fuera)"""
    q0=np.array(q0,np.float64); mx=cv2.GaussianBlur(a.max(2).astype(np.float32),(0,0),1.0); c=q0.mean(0); lines=[]
    for i in range(4):
        p,pn=q0[i],q0[(i+1)%4]; e=pn-p; L=np.hypot(*e); d=e/L; nrm=np.array([d[1],-d[0]])
        if np.dot(nrm,(p+pn)/2-c)<0: nrm=-nrm
        pts=[]
        for u in np.linspace(0.12,0.88,n):
            b=p+e*u
            for s in np.arange(-inside+4,outside,0.5):
                x,y=b+nrm*s
                if not(2<=x<W-2 and 2<=y<H-2): break
                if all(mx[int((b+nrm*(s+s2))[1]),int((b+nrm*(s+s2))[0])]<thr for s2 in (0,1,2)): pts.append(b+nrm*s); break
        if len(pts)<5: return None
        P=np.array(pts); c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
        for _ in range(2):
            r=np.abs((P-c0)@np.array([-dd[1],dd[0]])); keep=r<=max(1.5,np.median(r)*2.5)
            if keep.sum()>=5: P=P[keep]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
        lines.append((c0,dd))
    return np.array([inter(lines[(i-1)%4],lines[i]) for i in range(4)])
def smooth(T,lo,hi,s=1.5):
    fs=[f for f in range(lo,hi+1) if f in T]; A=np.array([T[f] for f in fs]); k=np.arange(-5,6); w=np.exp(-0.5*(k/s)**2); w/=w.sum()
    pad=np.pad(A,((5,5),(0,0),(0,0)),mode='edge'); S=sum(w[i]*pad[i:i+len(fs)] for i in range(len(k)))
    for i,f in enumerate(fs): T[f]=S[i]
def refit_range(T,f0,f1,minw=400,thr=30):
    ok=bad=0; seq=frames(f0/FPS,f1-f0+1)
    for k,a in seq:
        f=f0+k
        if f not in T: continue
        q0=T[f]
        if np.hypot(*(q0[1]-q0[0]))<minw: continue
        r=refine_edges(a,q0,thr=thr)
        if r is not None and iou(q0,r)>0.78: T[f]=r; ok+=1
        else: bad+=1
    return ok,bad
def back(seed_q,seed_f,f_to):
    """flujo óptico hacia atrás: cuadros seed_f → f_to (f_to < seed_f); devuelve {frame: quad} sin incluir la semilla"""
    n=seed_f-f_to+1; im=[a.copy() for k,a in frames(f_to/FPS,n)][::-1]
    return {seed_f-i:np.array(q,np.float64) for i,q in enumerate(track(im,seed_q)) if i>0}
# ── laptop: bordes reajustados (42.0–57.8 s) ──
L=Q['laptop']; ok,bad=refit_range(L,1009,1387); print('laptop reajustada',ok,'sin ajuste',bad)
smooth(L,1009,1387,1.6)
# ── extensión hacia atrás de la mesa ──
F0=826   # 34.42 s
for key in ('laptop','tableta','tel_mesa','tab_peq'):
    T=Q[key]; f1=min(T); T.update(back(T[f1],f1,F0)); print(key,'extendida a',min(T))
# ── laptop de B4: hacia atrás hasta 57.5 s y bordes reajustados ──
B=Q['lap_b4']; f1=min(B); B.update(back(B[f1],f1,1380)); print('lap_b4 desde',min(B))
ok,bad=refit_range(B,1394,max(B)); print('lap_b4 reajustada',ok,'sin ajuste',bad); smooth(B,1394,max(B),1.6)
# ── teléfono en la mano: máscara de la pantalla clara ──
P=Q['telefono']; n0=1500; n1=1546; got={}
prev=P[n0].copy()
for k,a in frames(n0/FPS,n1-n0+1):
    f=n0+k; cs=cands(a,'phone')
    if not cs: continue
    sc,qq=max(((iou(P[f],c[1]),c[1]) for c in cs),key=lambda z:z[0])
    if sc>0.6: got[f]=qq
print('teléfono por máscara',len(got),'de',n1-n0+1); 
for f,qq in got.items():
    # mismo orden de esquinas que el cuadrilátero previo (tl,tr,br,bl): se elige el giro cíclico más cercano
    ref=P[f]; best=min(range(4),key=lambda r:np.sum((np.roll(qq,-r,axis=0)-ref)**2)); P[f]=np.roll(qq,-best,axis=0)
ok,bad=refit_range(P,n0,n1,minw=150,thr=85); print('teléfono reajustado',ok,'sin ajuste',bad)
smooth(P,n0,n1,1.4)
json.dump({k:{str(f):v.tolist() for f,v in T.items()} for k,T in Q.items()},open(os.path.join(D,'quads_cine_v2_v6.json'),'w'))
print({k:(min(T),max(T),len(T)) for k,T in Q.items()})
