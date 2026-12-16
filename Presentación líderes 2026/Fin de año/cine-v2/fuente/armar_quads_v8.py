"""Cine v2 · cuadriláteros v8. Parte de quads_cine_v2_v6.json (no se toca) y escribe quads_cine_v2_v8.json.

Problema de la v7: en la mesa (34.4–38.9 s) la tableta, el teléfono y la tableta pequeña llevaban cuadriláteros del flujo óptico
desplazados 20–30 px, así que la interfaz no llenaba la pantalla (franjas crema) y en el teléfono se salía del bisel.
Solución: en cada cuadro se segmenta la pantalla clara (crema) dentro de una zona de búsqueda alrededor del cuadrilátero previo,
se toma el contorno de la máscara y se ajusta una recta a cada lado (sin las esquinas redondeadas); las rectas se cruzan en las
cuatro esquinas. Después se suaviza en el tiempo.

 · laptop 826–1008, tableta, tel_mesa, tab_peq: por máscara de pantalla clara
 · teléfono en la mano (1428–1583 = 59.5–66.0 s): por máscara desde que la pantalla se ilumina (antes iba sin cubrir, se veían los óvalos)
Se ejecuta después de armar_quads_v6.py."""
import sys, os, json, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'rastreo'))
from trk2 import frames, iou, FPS, W, H
Q={k:{int(f):np.array(v,np.float64) for f,v in T.items()} for k,T in json.load(open(os.path.join(D,'quads_cine_v2_v6.json'))).items()}

def inter(l1,l2):
    (p1,d1),(p2,d2)=l1,l2; A=np.array([d1,-d2]).T
    if abs(np.linalg.det(A))<1e-6: return None
    s=np.linalg.solve(A,p2-p1); return p1+s[0]*d1

def mask_of(a,thr,sat_max,mode='mn'):
    if mode=='L':                                    # luminosidad (Lab): la cara del teléfono de la mesa es crema uniforme (L≈180) y su canal azul (≈134) caía justo bajo el umbral 135 de «mn»
        m=(cv2.cvtColor(a,cv2.COLOR_BGR2LAB)[:,:,0]>=thr).astype(np.uint8)*255
    else:
        mx=a.max(2).astype(np.int32); mn=a.min(2).astype(np.int32)
        m=((mn>=thr)&((mx-mn)<sat_max)).astype(np.uint8)*255
    return cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))

def fit_quad(a,prev,thr=135,sat_max=95,pad=46,minfrac=0.55,mode='mn'):
    """Cuadrilátero de la pantalla clara cercana a `prev` (4x2, tl,tr,br,bl) o None."""
    roi=np.zeros((H,W),np.uint8); cv2.fillPoly(roi,[prev.astype(np.int32)],255)
    roi=cv2.dilate(roi,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pad+1,2*pad+1)))
    m=mask_of(a,thr,sat_max,mode)&roi
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,connectivity=8)
    if n<2: return None
    pm=np.zeros((H,W),np.uint8); cv2.fillPoly(pm,[prev.astype(np.int32)],1)
    best=None
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]<400: continue
        comp=(lab==i); ov=(comp&(pm>0)).sum()
        if best is None or ov>best[0]: best=(ov,i)
    if best is None: return None
    comp=(lab==best[1]).astype(np.uint8)*255
    cs,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea).reshape(-1,2).astype(np.float64)
    hull=cv2.convexHull(c.astype(np.float32)).reshape(-1,2).astype(np.float64)
    # lados aproximados: los cuatro del cuadrilátero previo, ajustados a la pantalla real
    q0=prev.copy(); lines=[]
    for it in range(2):
        lines=[]
        for i in range(4):
            p,pn=q0[i],q0[(i+1)%4]; e=pn-p; L=np.hypot(*e); d=e/L; nrm=np.array([-d[1],d[0]])
            rel=(c-p); u=(rel*d).sum(1)/L; v=(rel*nrm).sum(1)
            sel=(u>0.16)&(u<0.84)&(np.abs(v)<max(14.0,0.12*L)) 
            if sel.sum()<8: return None
            P=c[sel]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
            for _ in range(2):
                r=np.abs(((P-c0)*np.array([-dd[1],dd[0]])).sum(1)); keep=r<=max(1.2,np.median(r)*2.5)
                if keep.sum()>=6: P=P[keep]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
            lines.append((c0,dd))
        q1=[]
        for i in range(4):
            x=inter(lines[(i-1)%4],lines[i])
            if x is None: return None
            q1.append(x)
        q0=np.array(q1)
    q=np.array(q1)
    if iou(prev,q)<minfrac: return None
    if (q[:,0].min()<3 or q[:,1].min()<3 or q[:,0].max()>W-3 or q[:,1].max()>H-3): return None      # pantalla cortada por el encuadre: el ajuste no es fiable
    lp=np.array([np.hypot(*(prev[(i+1)%4]-prev[i])) for i in range(4)]); lq=np.array([np.hypot(*(q[(i+1)%4]-q[i])) for i in range(4)])
    if np.any(lq/lp<0.72) or np.any(lq/lp>1.38): return None
    return q

def smooth(T,fs,s=1.4):
    A=np.array([T[f] for f in fs]); k=np.arange(-5,6); w=np.exp(-0.5*(k/s)**2); w/=w.sum()
    pad=np.pad(A,((5,5),(0,0),(0,0)),mode='edge'); S=sum(w[i]*pad[i:i+len(fs)] for i in range(len(k)))
    for i,f in enumerate(fs): T[f]=S[i]

def refit(key,f0,f1,thr=135,sat_max=95,pad=46,minfrac=0.55,mode='mn'):
    """Ajusta por máscara; donde no se puede (destello, pantalla fuera del encuadre) se conserva el cuadrilátero previo más la
    corrección de los cuadros buenos vecinos (interpolada; después del último cuadro bueno decae a 0 en 12 cuadros)."""
    T=Q[key]; old={f:T[f].copy() for f in T}; good={}; prev=None; fs=[]
    for k,a in frames(f0/FPS,f1-f0+1):
        f=f0+k
        if f not in T: continue
        fs.append(f)
        p0=T[f] if prev is None else prev
        r=fit_quad(a,p0,thr,sat_max,pad,minfrac,mode)
        if r is None and prev is not None: r=fit_quad(a,old[f],thr,sat_max,pad,minfrac,mode)
        if r is not None: good[f]=r; prev=r
    if not good: print(key,'sin ajuste'); return 0,len(fs)
    gk=sorted(good); delta=np.array([good[f]-old[f] for f in gk])          # (n,4,2)
    for f in fs:
        if f in good: T[f]=good[f]; continue
        d=np.zeros((4,2))
        for i in range(4):
            for j in range(2): d[i,j]=np.interp(f,gk,delta[:,i,j])
        if f>gk[-1]: d=d*max(0.0,1-(f-gk[-1])/12.0)
        T[f]=old[f]+d
    smooth(T,fs); print(key,'ajustados',len(good),'sin ajuste',len(fs)-len(good)); return len(good),len(fs)-len(good)

def extend_back(key,f_seed,f_to,thr=135,sat_max=95,pad=46,minfrac=0.45):
    """Prolonga hacia atrás (f_seed-1 … f_to) con el ajuste por máscara, encadenando cada cuadro con el siguiente; se detiene si deja de haber pantalla clara."""
    T=Q[key]; seq=list(frames(f_to/FPS,f_seed-f_to+1)); prev=T[f_seed]; got=0
    for k,a in reversed(seq):
        f=f_to+k
        if f>=f_seed: continue
        r=fit_quad(a,prev,thr,sat_max,pad,minfrac)
        if r is None: print(key,'se detiene en',f,'(%.2f s)'%(f/FPS)); break
        T[f]=r; prev=r; got+=1
    print(key,'extendido hacia atrás',got,'cuadros; empieza en',min(T)); smooth(T,sorted(f for f in T if f<f_seed+6 and f>=min(T)),1.2); return got

if __name__=='__main__':
    which=sys.argv[1:] or ['laptop','tableta','tel_mesa','tab_peq','telefono']
    cfg={'laptop':(826,1008),'tableta':(826,934),'tel_mesa':(826,931),'tab_peq':(826,881)}
    for k in which:
        if k=='tel_mesa': refit(k,*cfg[k],thr=155,pad=60,mode='L')           # v8b: por luminosidad (ver mask_of)
        elif k in cfg: refit(k,*cfg[k])
    if 'telefono' in which:
        extend_back('telefono',1448,1425); refit('telefono',min(Q['telefono']),1546)
    json.dump({k:{str(f):v.tolist() for f,v in T.items()} for k,T in Q.items()},open(os.path.join(D,'quads_cine_v2_v8.json'),'w'))
    print('listo')
