"""Cine v2 · v8c: estabiliza y completa los cuadriláteros de quads_cine_v2_v8.json → quads_cine_v2_v8c.json (la v8 y la v8b se conservan).
Qué corrige (revisión de Alan del 15 dic, 6 capturas):
 · lap_b4: salto de 34 px en la esquina inferior izquierda entre los cuadros 1393 y 1394 (58.04 s: «brincoteo») y la laptop B4 se quedaba sin imagen mientras seguía en cuadro (59.5–60.0 s)
 · telefono (mano): temblor cuadro a cuadro (aceleración mediana 0.7 px, p90 2 px de 1080p) → filtro de atípicos + Savitzky-Golay
 · laptop principal: pico de 5.5 px a 42.0 s (cuadros 1008–1010)
Uso:  python3 -I estabilizar_v8c.py   (después de armar_quads_v8.py y armar_quads_v8b.py)"""
import json, os, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.join(D,'..','corte-base','cine_v2_corte_base_720p.mp4')
Q=json.load(open(os.path.join(D,'quads_cine_v2_v8.json')))
def get(k): return {int(f):np.array(v,np.float64).reshape(4,2) for f,v in Q[k].items()}
def stack(T,fr): return np.stack([T[f].reshape(-1) for f in fr])
def hampel(P,h=3,k=3.0,floor=1.2):
    """sustituye por la mediana local las coordenadas que se salen más de k·MAD (con un piso en px); devuelve P limpio y cuántas se tocaron"""
    out=P.copy(); n=0
    for i in range(len(P)):
        a,b=max(0,i-h),min(len(P),i+h+1); w=P[a:b]; med=np.median(w,0); mad=np.median(np.abs(w-med),0)
        bad=np.abs(P[i]-med)>np.maximum(k*1.4826*mad,floor)
        if bad.any(): out[i,bad]=med[bad]; n+=int(bad.sum())
    return out,n
def sg(P,h,order=3):
    """Savitzky-Golay con ventana 2h+1; en los bordes la ventana se desplaza (no se encoge) y se evalúa en el punto"""
    n=len(P); out=np.empty_like(P); x=np.arange(n)
    for i in range(n):
        a=min(max(0,i-h),max(0,n-(2*h+1))); b=min(n,a+2*h+1); xs=x[a:b]-i
        co=np.polyfit(xs,P[a:b],min(order,len(xs)-1)); out[i]=np.polyval(co,0) if co.ndim==1 else np.array([np.polyval(co[:,j],0) for j in range(P.shape[1])])
    return out
def acc(P): return np.abs(np.diff(P,2,axis=0)).max(1)*1.5     # px de 1080p
def put(k,fr,P):
    for f,p in zip(fr,P): Q[k][str(int(f))]=p.reshape(4,2).tolist()
rep={}
# ── 1) teléfono de la mano ──
T=get('telefono'); fr=list(range(1440,1547)); P=stack(T,fr); a0=acc(P)
P2,n=hampel(P,h=3,k=3.0,floor=1.5)
ini=3                                     # los cuadros 1440–1442 se fijaron a mano (el teléfono gira de canto): no se tocan
Pf=P2.copy(); Pf[ini:12]=sg(P2[:],2)[ini:12]; Pf[12:]=sg(P2[12:],5)           # a partir de 60.5 s ventana de 11 cuadros
Pf[10:14]=0.5*(Pf[10:14]+sg(P2,3)[10:14])
put('telefono',fr,Pf); rep['telefono']=(n,float(np.median(a0)),float(np.percentile(a0,90)),float(np.median(acc(Pf))),float(np.percentile(acc(Pf),90)))
# ── 2) laptop principal: atípicos ──
T=get('laptop'); fr=sorted(T); P=stack(T,fr); a0=acc(P); P2,n=hampel(P,h=4,k=3.0,floor=1.0); put('laptop',fr,P2); rep['laptop']=(n,float(a0.max()),float(acc(P2).max()))
# ── 3) mesa ──
for k in ('tableta','tel_mesa','tab_peq'):
    T=get(k); fr=sorted(T); P=stack(T,fr); a0=acc(P); P2,n=hampel(P,h=3,k=3.0,floor=1.0); Ps=sg(P2,3); Ps[:3]=P2[:3]; put(k,fr,Ps); rep[k]=(n,float(np.percentile(a0,90)),float(np.percentile(acc(Ps),90)))
# ── 4) laptop B4 ──
T=get('lap_b4'); fr=list(range(1394,1426)); P=stack(T,fr); P2,n=hampel(P,h=3,k=3.0,floor=1.0); Pb=sg(P2,3)
Pb[-3:]=P2[-3:]                                                  # los últimos cuadros se dejan como los midió la máscara
for i,f in enumerate(fr): T[f]=Pb[i].reshape(4,2)
# hacia atrás (1380–1393): la disolvencia de B3 a B4 enseña B4 en su arranque; se prolonga con la parábola de los primeros 9 cuadros hasta su vértice (velocidad 0) y se queda quieta
x=np.arange(1394,1403); co=[np.polyfit(x,Pb[:9,j],2) for j in range(8)]
for f in range(1393,1379,-1):
    v=[]
    for c in co:
        xv=-c[1]/(2*c[0]) if abs(c[0])>1e-9 else -1e9
        ff=max(f,xv) if c[0]>0 else min(f,xv) if False else f
        v.append(np.polyval(c,ff))
    T[f]=np.array(v).reshape(4,2)
# guarda de cordura: no dejar que la parábola vuelva a alejarse (si la velocidad cambia de signo, quedarse en el vértice)
for j in range(8):
    seq=[T[f].reshape(-1)[j] for f in range(1380,1395)]
    d=np.diff(seq); sgn=np.sign(Pb[1,j]-Pb[0,j])
    for i in range(len(d)-1,-1,-1):
        if d[i]*sgn<0 or abs(d[i])>abs(Pb[1,j]-Pb[0,j])+0.5:           # va en sentido contrario o más rápido que el primer paso real → mantener
            for f in range(1380,1380+i+1):
                v=T[f].reshape(-1); v[j]=seq[i+1]; T[f]=v.reshape(4,2)
            break
put('lap_b4',sorted(T),stack(T,sorted(T)))
# ── 5) laptop B4: borde derecho medido en el video (perfil de luminancia: pantalla → bisel) y salida del cuadro ──
# el cuadrilátero original se descolgaba del borde real desde 1420 (hasta 27 px a 59.4 s) y se quedaba quieto mientras la laptop seguía saliendo (a ~20 px por cuadro, 1417–1437)
cap=cv2.VideoCapture(BASE)
def gray(f): cap.set(cv2.CAP_PROP_POS_FRAMES,f); ok,a=cap.read(); return cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.0)
def drop(p,i0,i1,sign,minstep):
    best=None; bv=0
    for i in range(max(i0,4),min(i1,len(p)-4)):
        d=sign*(p[i-3]-p[i+3])
        if d>bv: bv=d; best=i
    return (best,bv) if best is not None and bv>=minstep else (None,bv)
def level_cross(p,i,lo_side=12):
    lv=0.5*(p[max(0,i-lo_side):i-4].mean()+p[i+4:i+10].min())
    for j in range(i-6,i+7):
        if 0<=j<len(p)-1 and p[j]>=lv>p[j+1]: return j+(p[j]-lv)/(p[j]-p[j+1])
    return float(i)
T=get('lap_b4'); xe_prev=None; v=0.0; ylast=None; meas={}
for f in range(1394,1438):
    g=gray(f); q=T[f] if f in T else T[f-1]; yt=q[:2,1].mean(); yb=q[2:,1].mean(); y0=int(yt+0.30*(yb-yt)); y1=int(yt+0.70*(yb-yt))
    pr=g[y0:y1].mean(0); xp=q[[1,2],0].mean() if xe_prev is None else xe_prev+v; W=34 if f<1416 else 14
    i,bv=drop(pr,int(xp-W),int(xp+W),+1,4)
    if i is None: break
    x=level_cross(pr,i)
    if xe_prev is not None: v=(x-xe_prev) if f<=1416 else 0.6*v+0.4*(x-xe_prev)
    xe_prev=x
    # bordes superior e inferior en la franja de columnas junto al borde derecho
    xm=int(max(20,min(1200,x-70))); cols=g[:,xm-25:xm+25].mean(1)
    def yline(side): return q[0:2,1].mean() if side=='t' else q[2:,1].mean()
    yt_m=None; yb_m=None
    a,_=drop(cols,int(yt-9),int(yt+9),-1,5)           # arriba: el bisel oscuro entra en la pantalla (sube al avanzar)
    ii=None
    for k in range(max(4,int(yt-9)),int(yt+9)):
        d=cols[k+3]-cols[k-3]
        if ii is None or d>ii[1]: ii=(k,d)
    if ii and ii[1]>=4: yt_m=float(ii[0])
    b,bvb=drop(cols,int(yb-9),int(yb+9),+1,5)
    if b is not None: yb_m=float(b)
    meas[f]=(x,yt_m,yb_m)
    # reconstruir el cuadrilátero de f a partir del de f-1 (cuadros ≥1417) o corregir el borde derecho (cuadros ≤1416)
    if f<=1416:
        dx=x-q[[1,2],0].mean()
        if abs(dx)>0.5: q=q.copy(); q[[1,2],0]+=dx; T[f]=q
    else:
        qp=T[f-1].copy(); dx=x-qp[[1,2],0].mean(); qn=qp+np.array([dx,0.0])      # traslación horizontal de todo el cuadrilátero
        # vertical: seguir el movimiento medido de los bordes si hay medida; si no, la velocidad del cuadro anterior
        ytq=qn[:2,1].mean(); ybq=qn[2:,1].mean()
        dyt=(yt_m-ytq)*0.6 if yt_m is not None else 0.0; dyb=(yb_m-ybq)*0.6 if yb_m is not None else 0.0
        qn[:2,1]+=dyt; qn[2:,1]+=dyb; T[f]=qn
for f in range(1438,1444): T[f]=T[1437]+np.array([-18.0*(f-1437),0.0])        # ya fuera de cuadro
put('lap_b4',sorted(T),stack(T,sorted(T)))
json.dump(Q,open(os.path.join(D,'quads_cine_v2_v8c.json'),'w'))
for k,v in rep.items(): print(k,[round(x,2) if isinstance(x,float) else x for x in v])
print('lap_b4 frames',min(T),max(T)); P=stack(T,sorted(T)); a=acc(P); print('lap_b4 acc max %.1f med %.2f p90 %.2f'%(a.max(),np.median(a),np.percentile(a,90)))
