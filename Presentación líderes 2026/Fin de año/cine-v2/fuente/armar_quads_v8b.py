"""Cine v2 · cuadriláteros v8b (segunda ronda del 15 dic). Se ejecuta DESPUÉS de armar_quads_v8.py y reescribe la clave «telefono».

Problema que reportó Alan: en el teléfono de la mano (60.0–64.3 s) la landing no cubría todo el aparato: al inicio se veía una
franja crema de canto, y al hacer zoom quedaban huecos blancos en los bordes. Medido con la máscara de la cara iluminada, el
cuadrilátero anterior dejaba fuera ~1 % de la cara (hasta 23 px a 64.3 s) y ~9 % en el primer cuadro útil.

Solución: se segmenta la CARA CLARA completa con luminosidad alta (L≥125) y croma bajo (a*≤134 en Lab): así los dedos (piel, a* alto)
quedan fuera y los bordes crema entran. Se toma el casco convexo del componente (rellena la muesca y los dedos que tapan el borde)
y se ajusta una recta por lado, igual que en armar_quads_v8.py. Los cuadros 1440–1442 (el teléfono gira de canto) no admiten el
ajuste por rectas; se fijan con el polígono de 4 vértices del casco.
Escribe quads_cine_v2_v8.json (la clave «telefono»)."""
import sys, os, json, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'rastreo')); sys.path.insert(0,D)
from trk2 import frames, iou, FPS, W, H
import armar_quads_v8 as A8

F_INI, F_FIN = 1443, 1546

def mask_la(a):
    """a: cuadro RGB (frames() lo entrega en RGB). Cara iluminada del teléfono: clara y poco cálida."""
    lab=cv2.cvtColor(cv2.cvtColor(a,cv2.COLOR_RGB2BGR),cv2.COLOR_BGR2LAB)
    m=((lab[:,:,0]>=125)&(lab[:,:,1]<=134)).astype(np.uint8)*255
    return cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))

def dens(h):
    """casco convexo → puntos cada ~1 px a lo largo de cada segmento"""
    out=[]
    for i in range(len(h)):
        p,q=h[i],h[(i+1)%len(h)]; n=max(2,int(np.hypot(*(q-p))))
        out.append(p+(q-p)*(np.arange(n)/n)[:,None])
    return np.vstack(out)

def fit(a,prev,pad=50,minfrac=0.45):
    roi=np.zeros((H,W),np.uint8); cv2.fillPoly(roi,[prev.astype(np.int32)],255)
    roi=cv2.dilate(roi,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pad+1,2*pad+1)))
    m=mask_la(a)&roi
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,connectivity=8)
    if n<2: return None
    pm=np.zeros((H,W),np.uint8); cv2.fillPoly(pm,[prev.astype(np.int32)],1)
    best=max(range(1,n),key=lambda i:((lab==i)&(pm>0)).sum())
    if st[best,cv2.CC_STAT_AREA]<400: return None
    comp=(lab==best).astype(np.uint8)*255
    cs,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea).reshape(-1,2).astype(np.float32)
    c=dens(cv2.convexHull(c).reshape(-1,2).astype(np.float64))
    q0=prev.copy()
    for it in range(2):
        lines=[]
        for i in range(4):
            p,pn=q0[i],q0[(i+1)%4]; e=pn-p; L=np.hypot(*e); d=e/L; nrm=np.array([-d[1],d[0]])
            rel=c-p; u=(rel*d).sum(1)/L; v=(rel*nrm).sum(1)
            sel=(u>0.14)&(u<0.86)&(np.abs(v)<max(14.0,0.12*L))
            if sel.sum()<8: return None
            P=c[sel]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
            for _ in range(2):
                r=np.abs(((P-c0)*np.array([-dd[1],dd[0]])).sum(1)); keep=r<=max(1.2,np.median(r)*2.5)
                if keep.sum()>=6: P=P[keep]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
            lines.append((c0,dd))
        q1=[]
        for i in range(4):
            x=A8.inter(lines[(i-1)%4],lines[i])
            if x is None: return None
            q1.append(x)
        q0=np.array(q1)
    q=np.array(q1)
    if iou(prev,q)<minfrac: return None
    lp=np.array([np.hypot(*(prev[(i+1)%4]-prev[i])) for i in range(4)]); lq=np.array([np.hypot(*(q[(i+1)%4]-q[i])) for i in range(4)])
    if np.any(lq/lp<0.7) or np.any(lq/lp>1.45): return None
    return q

if __name__=='__main__':
    A8.Q.clear()          # armar_quads_v8 carga v6 al importarse: se parte del v8 ya generado (laptop, tableta, mesa…)
    A8.Q.update({k:{int(f):np.array(v,np.float64) for f,v in TT.items()} for k,TT in json.load(open(os.path.join(D,'quads_cine_v2_v8.json'))).items()})
    T=A8.Q['telefono']; old={f:T[f].copy() for f in T}
    good={}; prev=None; fs=[]
    for k,a in frames(F_INI/FPS,F_FIN-F_INI+1):
        f=F_INI+k; fs.append(f)
        r=fit(a,old[f] if prev is None else prev)
        if r is None: r=fit(a,old[f])
        if r is not None: good[f]=r; prev=r
    print('telefono ajustados',len(good),'de',len(fs))
    gk=sorted(good); delta=np.array([good[f]-old[f] for f in gk])
    for f in fs:
        if f in good: T[f]=good[f]; continue
        d=np.array([[np.interp(f,gk,delta[:,i,j]) for j in range(2)] for i in range(4)])
        if f>gk[-1]: d=d*max(0.0,1-(f-gk[-1])/12.0)
        T[f]=old[f]+d
    A8.smooth(T,fs,1.2)
    # cuadros 1441–1442 (giro de canto): polígono de 4 vértices del casco, medido a mano sobre la cuadrícula de diagnóstico
    T[1440]=np.array([[505,355],[522,342],[627,485],[607,498]],np.float64)      # casi de canto (60.0 s): franja de ~21 px; sin este cuadro se veía la cara cruda en un cuadro
    T[1441]=np.array([[502,334],[552,363],[617,500],[570,477]],np.float64)
    T[1442]=np.array([[502,315],[563,356],[608,507],[531,460]],np.float64)
    json.dump({k:{str(f):v.tolist() for f,v in TT.items()} for k,TT in A8.Q.items()},open(os.path.join(D,'quads_cine_v2_v8.json'),'w'))
    print('listo')
