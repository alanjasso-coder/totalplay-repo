"""Cine v2 · arma la tabla de cuadriláteros (esquinas tl,tr,br,bl en 1280x720) de las pantallas del corte base.
Tramos: L = laptop (35.8–57.9 s), P = teléfono (60.8–67.5 s). Fuentes: máscara de color (rastreo/lap.json, ph.json) y
flujo óptico + homografía (rastreo/lapk.json, y LK nuevo en el teléfono). Salida: quads_cine_v2.json  {tramo: {frame: [[x,y]*4]}}."""
import sys, os, json, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'rastreo'))
from trk2 import frames, FPS
from trk3 import track
R=lambda f: json.load(open(os.path.join(D,'rastreo',f)))
lap, lapk, ph = R('lap.json'), R('lapk.json'), R('ph.json')
q=lambda d,f: np.array(d[str(f)]['q'],np.float64)
out={}
# ── laptop ──
L={}
for f in range(859,1009):
    assert lap[str(f)] and lap[str(f)]['md']=='cream', f
    L[f]=q(lap,f)
a,b=q(lap,1008),q(lapk,1036)
for f in range(1009,1036): u=(f-1008)/28.0; L[f]=a*(1-u)+b*u
for f in range(1036,1388): L[f]=q(lapk,f)
out['laptop']=L
# ── teléfono ──
P={}
for f in range(1459,1549): P[f]=q(ph,f)
def lk(seed_f, t_from, t_to, backward=False):
    n=int(round((t_to-t_from)*FPS))+1
    imgs=[a.copy() for k,a in frames(t_from,n)]
    if backward: imgs=imgs[::-1]
    res=track(imgs, q(ph,seed_f)); base=seed_f; step=-1 if backward else 1
    return {base+step*i: np.array(r,np.float64) for i,r in enumerate(res)}
fw=lk(1548,64.5,66.0-1/FPS)           # 64.5 → 65.96 (B4, plano cerrado sobre la pantalla)
for f in range(1549,1584): P[f]=fw[f]
out['telefono']=P
phb5=R('ph_b5.json')                  # B5 (teléfono vertical sobre el mapa): máscara de color en 66.4–67.9 s; 66.0–66.4 lo cubre el destello
P2={f:q(phb5,f) for f in range(1594,1622)}
out['telefono_b5']=P2
# ── tableta grande de la mesa (35.8–38.9 s): máscara de color hasta que sale por la izquierda, luego flujo óptico ──
from trk2 import cands, iou
T0,T1=35.8,37.7; n=int(round((T1-T0)*FPS))+1; f0=int(round(T0*FPS))
imgs=[a.copy() for k,a in frames(T0,n)]
seedf=int(round(36.4*FPS))-f0
cs=[(ar,qq) for ar,qq in cands(imgs[seedf],'phone') if qq[:,0].mean()<480]
TB={f0+seedf:max(cs,key=lambda c:c[0])[1]}
for rng_ in (range(seedf-1,-1,-1),range(seedf+1,n)):
    prev=TB[f0+seedf]
    for i in rng_:
        ok=[(iou(prev,qq),qq) for ar,qq in cands(imgs[i],'phone')]
        sc,qq=max(ok,key=lambda c:c[0]); assert sc>0.5,(i,sc); prev=qq; TB[f0+i]=qq
def lk2(seed_q, t_from, t_to):
    m=int(round((t_to-t_from)*FPS))+1; im=[a.copy() for k,a in frames(t_from,m)]
    return track(im, seed_q)
fb=lk2(TB[f0+n-1],T1,38.9)
for i,qq in enumerate(fb): TB[f0+n-1+i]=np.array(qq,np.float64)
out['tableta']=TB
# ── suavizado temporal (gauss σ=1.2 cuadros) por tramo contiguo ──
def smooth(T, runs, s=1.2):
    for lo,hi in runs:
        fs=list(range(lo,hi+1)); A=np.array([T[f] for f in fs])      # n,4,2
        k=np.arange(-4,5); w=np.exp(-0.5*(k/s)**2); w/=w.sum()
        pad=np.pad(A,((4,4),(0,0),(0,0)),mode='edge')
        S=sum(w[i]*pad[i:i+len(fs)] for i in range(len(k)))
        for i,f in enumerate(fs): T[f]=S[i]
smooth(out['laptop'],[(859,1387)]); smooth(out['telefono'],[(1459,1583)]); smooth(out['telefono_b5'],[(1594,1621)]); smooth(out['tableta'],[(min(TB),max(TB))])
json.dump({k:{str(f):v.tolist() for f,v in T.items()} for k,T in out.items()},open(os.path.join(D,'quads_cine_v2.json'),'w'))
print({k:len(T) for k,T in out.items()})
