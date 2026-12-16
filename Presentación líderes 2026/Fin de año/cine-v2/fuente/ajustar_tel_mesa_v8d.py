"""Cine v2 · v8d · teléfono de la mesa (38.5–39.5 s): cuadrilátero con los bordes que SÍ se ven.
El teléfono se sale del cuadro por la derecha y por abajo; el ajuste por máscara de la v8c se rendía cuando el cuadrilátero tocaba el borde del encuadre y la extrapolación lineal
dejaba la textura corta y flotando. Aquí, en cada cuadro:
 · se segmenta la cara clara del teléfono (luminosidad Lab) cerca del cuadrilátero anterior y se toma su contorno SIN los puntos pegados al borde del encuadre;
 · se ajusta una recta a cada lado del que haya contorno visible (el izquierdo y el superior hasta casi el final);
 · las esquinas con dos lados medidos salen de su cruce; el largo de los lados y los lados fuera de cuadro se prolongan con una tendencia suave (log-lineal) de los cuadros bien medidos.
Así lo que se ve (los bordes dentro del encuadre) coincide con el teléfono real y lo que no se ve solo tiene que ser continuo.
Valida contra la medida de la v8c en los cuadros 913–924 (donde el ajuste por máscara era bueno).
Uso: python3 -I ajustar_tel_mesa_v8d.py [--json]  → escribe tel_mesa_v8d.json con los cuadrilátero (720p) de 913 a 946"""
import os, sys, json, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); W,H=1280,720
Q=json.load(open(os.path.join(D,'quads_cine_v2_v8c.json'))); TM={int(f):np.array(v,float) for f,v in Q['tel_mesa'].items()}
CORTE=os.path.join(D,'..','corte-base','cine_v2_corte_base_720p.mp4')
THR=155
def inter(p1,d1,p2,d2):
    A=np.array([d1,-d2]).T
    if abs(np.linalg.det(A))<1e-6: return None
    s=np.linalg.solve(A,p2-p1); return p1+s[0]*d1
def read_frames(f0,f1):
    cap=cv2.VideoCapture(CORTE); cap.set(cv2.CAP_PROP_POS_FRAMES,f0); out={}
    for f in range(f0,f1+1):
        ok,a=cap.read()
        if not ok: break
        out[f]=a
    return out
def mask(a,prev,pad=60):
    L=cv2.cvtColor(a,cv2.COLOR_BGR2LAB)[:,:,0]; m=((L>=THR)*255).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    roi=np.zeros((H,W),np.uint8); cv2.fillPoly(roi,[prev.astype(np.int32)],255); roi=cv2.dilate(roi,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pad+1,2*pad+1))); m&=roi
    n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    pm=np.zeros((H,W),np.uint8); cv2.fillPoly(pm,[prev.astype(np.int32)],1); best=None
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]<150: continue
        ov=((lab==i)&(pm>0)).sum()
        if best is None or ov>best[0]: best=(ov,i)
    if best is None: return None
    comp=(lab==best[1]).astype(np.uint8)*255
    cs,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea).reshape(-1,2).astype(float)
    ok=(c[:,0]>2)&(c[:,0]<W-3)&(c[:,1]>2)&(c[:,1]<H-3)                # fuera los puntos pegados al borde del encuadre: ahí el contorno es el del cuadro, no el del teléfono
    return c[ok]
def fit_line(P):
    c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
    for _ in range(3):
        r=np.abs(((P-c0)*np.array([-dd[1],dd[0]])).sum(1)); keep=r<=max(1.0,np.median(r)*2.5)
        if keep.sum()>=8: P=P[keep]; c0=P.mean(0); dd=np.linalg.svd(P-c0)[2][0]
    return c0,dd,len(P)
def measure_edges(c,prev):
    """rectas medidas por lado (0 arriba, 1 derecha, 2 abajo, 3 izquierda): (punto, dirección) o None si casi no se ve"""
    out=[]
    for i in range(4):
        p,pn=prev[i],prev[(i+1)%4]; e=pn-p; L=np.hypot(*e); d=e/L; nrm=np.array([-d[1],d[0]])
        rel=c-p; u=(rel*d).sum(1)/L; v=(rel*nrm).sum(1)
        sel=(u>0.10)&(u<0.90)&(np.abs(v)<max(14.0,0.12*L))
        if sel.sum()<14: out.append(None); continue
        P=c[sel]; span=np.ptp((P*d).sum(1))
        if span<30: out.append(None); continue
        pt,dr,n=fit_line(P); 
        if (dr*d).sum()<0: dr=-dr
        out.append((pt,dr,span))
    return out
def ang(v): return np.arctan2(v[1],v[0])
def trend(fr,y,f,deg=1):
    """valor en f de un ajuste polinómico de y(fr)"""
    return np.polyval(np.polyfit(np.array(fr,float),np.array(y,float),deg),f)
def run(F0=906,F1=946,FREF=None,dbg=None):
    FREF=F0-1 if FREF is None else FREF
    fr=read_frames(F0-1,F1); res={}; prev=TM[F0-1].copy(); hist=[]
    # historial «bueno» (de la v8c) para prolongar largos y ángulos: cuadros FREF-10…FREF
    for f in range(FREF-10,FREF+1):
        q=TM[f]; hist.append((f,[np.hypot(*(q[(i+1)%4]-q[i])) for i in range(4)],[ang(q[(i+1)%4]-q[i]) for i in range(4)]))
    vel=np.zeros(2); tl=[prev[0]]
    for f in range(F0,F1+1):
        a=fr[f]; c=mask(a,prev); 
        if c is None or len(c)<30:
            q=prev+vel; res[f]=q; prev=q.copy(); tl.append(q[0])
            if dbg is not None: dbg[f]=(np.zeros((0,2)),[None]*4)
            continue
        E=measure_edges(c,prev)
        hf=[h[0] for h in hist[-10:]]
        lens=[np.exp(trend(hf,[np.log(h[1][i]) for h in hist[-10:]],f)) for i in range(4)]
        angs=[]
        for i in range(4):
            ys=np.unwrap([h[2][i] for h in hist[-10:]]); angs.append(trend(hf,ys,f))
        dirs=[np.array([np.cos(t),np.sin(t)]) for t in angs]
        # recta de cada lado: medida si hay, si no la del cuadrilátero anterior desplazada (se refina con las esquinas)
        # esquinas: TL (0), TR (1), BR (2), BL (3); lado i va de la esquina i a la i+1
        q=np.zeros((4,2))
        def blend_dir(e,trend_d):
            if e is None: return None
            wgt=min(1.0,e[2]/140.0); d_=wgt*e[1]+(1-wgt)*trend_d
            return (e[0],d_/np.linalg.norm(d_),e[2])
        E[0]=blend_dir(E[0],dirs[0]); E[3]=blend_dir(E[3],-dirs[3] if (E[3] is not None and (E[3][1]*dirs[3]).sum()<0) else dirs[3])
        L_top,L_left=E[0],E[3]
        if L_top is not None and L_left is not None: q[0]=inter(L_top[0],L_top[1],L_left[0],L_left[1])
        elif L_left is not None:
            q[0]=inter(prev[0],dirs[0],L_left[0],L_left[1])                        # arriba no se mide: su recta pasa por la esquina previa con el ángulo tendido
        elif L_top is not None: q[0]=inter(L_top[0],L_top[1],prev[0],dirs[3])
        else: q[0]=prev[0]+vel                                                          # nada visible: la esquina sigue su paso
        dT=L_top[1] if L_top is not None else dirs[0]; dL=-L_left[1] if L_left is not None else -dirs[3]   # arriba hacia la derecha; izquierda hacia abajo
        if (dL*np.array([0,1])).sum()<0: dL=-dL
        if (dT*np.array([1,0])).sum()<0: dT=-dT
        Rt=E[1]; Bt=E[2]
        # TR: cruce de arriba y derecha si ambos se miden; si no, sobre la recta de arriba a la distancia tendida
        x=inter(L_top[0],L_top[1],Rt[0],Rt[1]) if (L_top is not None and Rt is not None) else None
        q[1]=x if x is not None else q[0]+dT*lens[0]
        x=inter(L_left[0],L_left[1],Bt[0],Bt[1]) if (L_left is not None and Bt is not None) else None
        q[3]=x if x is not None else q[0]+dL*lens[3]
        # BR: cruce del lado derecho (medido, o por TR con el ángulo tendido) y el inferior (medido, o por BL con el ángulo tendido)
        dR=Rt[1] if Rt is not None else dirs[1]; pR=Rt[0] if Rt is not None else q[1]
        dB=Bt[1] if Bt is not None else -dirs[2]; pB=Bt[0] if Bt is not None else q[3]
        x=inter(pR,dR,pB,dB); q[2]=x if x is not None else q[1]+(q[3]-q[0])
        res[f]=q; prev=q.copy(); tl.append(q[0]); vel=np.mean(np.diff(np.array(tl[-5:]),axis=0),axis=0)
        hist.append((f,[np.hypot(*(q[(i+1)%4]-q[i])) for i in range(4)],[ang(q[(i+1)%4]-q[i]) for i in range(4)]))
        if dbg is not None: dbg[f]=(c,E)
    return res,fr
def edge_width(a,q,side=0,lo=0.2,hi=0.8):
    """ancho (px de 720p) entre el 20 y el 80 % del escalón de luminosidad en un lado, promediado a lo largo del lado visible; None si no hay lado visible"""
    L=cv2.cvtColor(a,cv2.COLOR_BGR2LAB)[:,:,0].astype(np.float32)
    p0,p1=q[side],q[(side+1)%4]; e=p1-p0; n=np.linalg.norm(e); d=e/n; nrm=np.array([-d[1],d[0]])
    if ((q.mean(0)-p0)*nrm).sum()<0: nrm=-nrm
    prof=[]
    for u in np.linspace(0.2,0.8,25):
        P=p0+d*n*u; pts=np.array([P+nrm*s for s in np.arange(-22,23)])
        if (pts<2).any() or (pts[:,0]>W-3).any() or (pts[:,1]>H-3).any(): continue
        prof.append(cv2.remap(L,pts[:,0].astype(np.float32).reshape(1,-1),pts[:,1].astype(np.float32).reshape(1,-1),cv2.INTER_LINEAR)[0])
    if len(prof)<4: return None
    pr=np.mean(prof,0); out=np.median(pr[:8]); inn=np.median(pr[-8:])
    if abs(inn-out)<12: return None
    sc=np.maximum.accumulate(np.clip((pr-out)/(inn-out),-0.2,1.2)); x=np.arange(len(pr))-22.0
    def cross(t):
        i=np.searchsorted(sc,t)
        return None if i<=0 or i>=len(sc) else x[i-1]+(t-sc[i-1])/(sc[i]-sc[i-1]+1e-9)*(x[i]-x[i-1])
    a_,b_=cross(lo),cross(hi); return None if a_ is None or b_ is None else float(b_-a_)
def smooth_seq(T,f0,f1,s=0.9):
    fs=list(range(f0,f1+1)); A=np.array([T[f] for f in fs]); k=np.arange(-4,5); w=np.exp(-0.5*(k/s)**2); w/=w.sum()
    pad=np.pad(A,((4,4),(0,0),(0,0)),mode='edge'); S=sum(w[i]*pad[i:i+len(fs)] for i in range(len(k)))
    return {f:S[i] for i,f in enumerate(fs)}
def build(F0=906,F1=946,BLEND=(906,920)):
    dbg={}; res,fr=run(F0=F0,F1=F1,dbg=dbg)
    out={}
    for f in range(F0,F1+1):
        w=min(1,max(0,(f-BLEND[0])/(BLEND[1]-BLEND[0]))); w=w*w*(3-2*w)
        out[f]=(1-w)*TM[f]+w*res[f] if f in TM else res[f]
    out=smooth_seq(out,F0,F1)
    # desenfoque del teléfono real (como el borde superior de su pantalla se ensancha mientras la cámara pasa): σ extra en px de 1080p, partiendo del cuadro 906 como «enfocado»
    wd={}
    for f in range(F0,F1+1):
        v=edge_width(fr[f],out[f],0)
        if v is not None: wd[f]=v
    for f in sorted(wd):                                      # fuera los picos (la máscara toca otra cosa): más de 1.8× la mediana de sus vecinos ±6
        vec=[wd[g] for g in range(f-6,f+7) if g!=f and g in wd]
        if len(vec)>=5 and wd[f]>1.8*np.median(vec): del wd[f]
    fk=sorted(wd); fs=np.arange(F0,F1+1)
    ws=np.interp(fs,fk,[wd[f] for f in fk]); ws=np.array([np.median(np.pad(ws,(3,3),mode='edge')[i:i+7]) for i in range(len(ws))])     # mediana de 7 cuadros: fuera los picos de máscara
    ws=np.convolve(np.pad(ws,(2,2),mode='edge'),np.ones(5)/5,mode='valid')
    sig=1.5*ws/1.683; s0=float(np.median(sig[:6]))
    sd=np.sqrt(np.maximum(0,sig**2-s0**2)); sd=np.maximum.accumulate(sd)                     # solo crece mientras la cámara se acerca
    return out,{int(f):float(v) for f,v in zip(fs,sd)},res,fr,dbg
if __name__=='__main__':
    out,sd,res,fr,dbg=build()
    print('validación contra la v8c (913–924), error de esquina en px de 1080p [TL TR BR BL]:')
    for f in range(913,925): print(f,np.round(np.linalg.norm((out[f]-TM[f])*1.5,axis=1),1))
    A=np.array([out[f] for f in range(906,947)]); acc=np.abs(np.diff(A,2,axis=0)).max(axis=(1,2))*1.5
    print('aceleración de esquinas (px de 1080p): mediana %.2f p90 %.2f máx %.2f'%(np.median(acc),np.percentile(acc,90),acc.max()))
    print('desenfoque σ extra (px 1080p):',{f:round(sd[f],1) for f in range(906,947,4)})
    if '--json' in sys.argv: json.dump({'quads':{str(f):out[f].tolist() for f in out},'desenfoque':{str(f):v for f,v in sd.items()}},open(os.path.join(D,'tel_mesa_v8d.json'),'w'))
    S=os.environ.get('SCR','.'); tiles=[]
    for f in (906,912,918,924,928,932,934,936,938,940,942,944):
        a=fr[f].copy(); cv2.polylines(a,[out[f].astype(np.int32)],True,(0,0,255),2)
        t=a[360:720,760:1280].copy(); cv2.putText(t,'f%d'%f,(6,18),cv2.FONT_HERSHEY_SIMPLEX,.6,(0,255,0),2); tiles.append(t)
    cv2.imwrite(os.path.join(S,'dg_v8d.png'),np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,12,4)]))
