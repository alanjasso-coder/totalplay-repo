"""Cine v2 · segunda tanda de cuadriláteros: teléfono y tableta pequeña de la mesa (35.8–38.9 s), laptop de B4 (57.8–59.7 s),
extensión del teléfono de B5 (67.5–68.3 s). Se ejecuta DESPUÉS de armar_quads.py: lee quads_cine_v2.json y le añade tramos."""
import sys, os, json, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'rastreo'))
from trk2 import frames, cands, iou, FPS
from trk3 import track
P=os.path.join(D,'quads_cine_v2.json')
Q={k:{int(f):np.array(v,np.float64) for f,v in T.items()} for k,T in json.load(open(P)).items()}
def run(seed_q, seed_t, t_a, t_b):
    """flujo óptico desde la semilla (cuadro del instante seed_t) hacia t_a (atrás) y t_b (adelante) → {frame: quad}"""
    fs=int(round(seed_t*FPS)); out={fs:np.array(seed_q,np.float64)}
    n=int(round((t_b-seed_t)*FPS))+1
    for i,q in enumerate(track([a.copy() for k,a in frames(seed_t,n)],seed_q)): out[fs+i]=np.array(q,np.float64)
    m=int(round((seed_t-t_a)*FPS))+1
    bw=[a.copy() for k,a in frames(t_a,m)][::-1]
    for i,q in enumerate(track(bw,seed_q)): out[fs-i]=np.array(q,np.float64)
    return out
def seed_from_mask(t, box, mode='phone'):
    """quad de la máscara cuyo centro cae dentro de box=(x0,y0,x1,y1); el de mayor área"""
    for k,a in frames(t,1):
        c=[(ar,q) for ar,q in cands(a,mode) if box[0]<=q[:,0].mean()<=box[2] and box[1]<=q[:,1].mean()<=box[3]]
        return max(c,key=lambda z:z[0])[1]
def kf(keys):
    """cuadriláteros leídos a mano en instantes clave {t: quad}; interpolación lineal por cuadro → {frame: quad}"""
    ts=sorted(keys); f0,f1=int(round(ts[0]*FPS)),int(round(ts[-1]*FPS)); out={}
    for f in range(f0,f1+1):
        t=f/FPS; i=max(j for j in range(len(ts)-1) if ts[j]<=t+1e-9); u=(t-ts[i])/(ts[i+1]-ts[i])
        out[f]=np.array(keys[ts[i]],np.float64)*(1-u)+np.array(keys[ts[i+1]],np.float64)*u
    return out
# teléfono sobre la mesa (35.9–38.8 s): el flujo óptico se pierde al acercarse la cámara → cuadriláteros leídos a mano
Q['tel_mesa']=kf({35.9:[[783,432],[850,432],[860,512],[778,510]], 36.3:[[800,435],[858,435],[873,513],[790,507]],
  37.2:[[835,432],[922,438],[953,540],[855,543]], 37.8:[[892,440],[1000,442],[1050,570],[930,593]],
  38.4:[[970,450],[1080,448],[1215,650],[1060,672]], 38.8:[[1082,472],[1200,468],[1330,615],[1115,640]]})
# tableta pequeña de la izquierda (35.8–36.7 s): semilla a 35.9 s
Q['tab_peq']=run(seed_from_mask(35.9,(0,380,300,560)),35.9,35.8,36.7)
# laptop de B4 (57.8–59.7 s): semilla manual a 58.4 s (pantalla gris con los dos óvalos)
Q['lap_b4']=run([[208,188],[766,184],[770,548],[210,552]],58.4,57.8,59.35)
# teléfono de B5 (cuadros 1616–1639 = 67.33–68.3 s): la máscara degenera desde 1616 → se reemplaza por cuadriláteros leídos a mano
B5=Q['telefono_b5']
for f in [f for f in B5 if f>=1616]: del B5[f]
ext=kf({1615/FPS:B5[1615].tolist(), 67.6:[[520,185],[612,176],[745,278],[650,297]], 67.8:[[536,170],[611,166],[730,248],[655,257]],
        68.0:[[546,158],[600,157],[718,223],[672,237]], 68.2:[[555,150],[605,148],[707,202],[662,213]]})
for f,q in ext.items():
    if f>1615: B5[f]=q
# teléfono de C2 en la mano (81.4–88.4 s): semilla leída a mano a 82.0 s (cuerpo del teléfono) y flujo óptico en ambos sentidos
Q['c2']=run([[413,165],[607,135],[757,553],[583,592]],82.0,80.2,87.8)
# teléfono en la mano, tramo previo (60.35–60.79 s): máscara de color hacia atrás desde el primer cuadro conocido (1459), esquinas ordenadas como teléfono horizontal
def land_order(pts4):
    pts=np.array(pts4,float); c=pts.mean(0); p=pts[np.argsort(np.arctan2(pts[:,1]-c[1],pts[:,0]-c[0]))]        # en sentido horario (y hacia abajo)
    best=None
    for i in range(4):
        a,b,c2,d=p[i],p[(i+1)%4],p[(i+2)%4],p[(i+3)%4]
        L=np.hypot(*(b-a))+np.hypot(*(d-c2)); Sh=np.hypot(*(c2-b))+np.hypot(*(a-d))
        if L>=Sh and (a[1]+b[1])<(c2[1]+d[1]) and b[0]>a[0]: best=[a,b,c2,d]
    return np.array(best if best is not None else p,float)
PH=Q['telefono']; prev=PH[1459].copy(); n0=int(round(60.3*FPS)); got={}
seq=[(n0+k,a.copy()) for k,a in frames(60.3,1459-n0)]            # cuadros n0 … 1458
for f,a in reversed(seq):
    cs=[(iou(prev,q),q) for ar,q in cands(a,'phone')]
    if not cs: break
    sc,q=max(cs,key=lambda c:c[0])
    if sc<0.4: break
    prev=land_order(q); got[f]=prev
Q['telefono'].update(got); print('teléfono previo',min(got) if got else None,len(got))
def smooth(T, lo, hi, s=1.2):
    fs=list(range(lo,hi+1)); A=np.array([T[f] for f in fs]); k=np.arange(-4,5); w=np.exp(-0.5*(k/s)**2); w/=w.sum()
    pad=np.pad(A,((4,4),(0,0),(0,0)),mode='edge'); S=sum(w[i]*pad[i:i+len(fs)] for i in range(len(k)))
    for i,f in enumerate(fs): T[f]=S[i]
for k in ('tel_mesa','tab_peq','lap_b4','c2'): smooth(Q[k],min(Q[k]),max(Q[k]))
smooth(Q['telefono_b5'],1594,max(Q['telefono_b5']),1.0)
json.dump({k:{str(f):v.tolist() for f,v in T.items()} for k,T in Q.items()},open(P,'w'))
print({k:(min(T),max(T),len(T)) for k,T in Q.items()})
