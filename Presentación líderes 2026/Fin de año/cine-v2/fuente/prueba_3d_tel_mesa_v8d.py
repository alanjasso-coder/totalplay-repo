"""PRUEBA DESCARTADA (v8d). Cine v2 · v8d · teléfono de la mesa (38.6–39.4 s): cuadrilátero por geometría 3D en vez de extrapolación.
Resultado: el modelo rígido no encaja ni con los cuadros de ajuste (error medio 9.5 px de 1080p) y la validación en cuadros reservados da 29 px de media (70 px máx): el clip generado no es geometría rígida y la pose por homografía de una laptop casi frontal está mal condicionada. Se usa ajustar_tel_mesa_v8d.py (bordes visibles medidos).

La cámara pasa pegada al teléfono y su pantalla se sale por la derecha y por abajo, así que el ajuste por máscara se acaba hacia el cuadro 925 y la extrapolación lineal
de la v8c dejaba la textura corta y «flotando». El teléfono está quieto sobre la mesa; la cámara es lo que se mueve, y se conoce por la laptop (rastreada sin problema):
 1. pose de cámara por cuadro = homografía del plano de la pantalla de la laptop (rectángulo de proporción conocida) con una focal f
 2. el teléfono = un rectángulo 3D fijo (centro, orientación, ancho) en el sistema de la laptop; se ajusta (con f) a los cuadriláteros medidos de los cuadros buenos
 3. se proyecta con la pose de cada cuadro → cuadrilátero físicamente consistente hasta que sale (incluidas las esquinas fuera del cuadro)
Validación: se ajusta con los primeros cuadros y se predicen los siguientes, donde sí hay medida (error de esquina en px de 1080p).
Uso: python3 -I ajustar_tel_mesa_v8d.py   (imprime la validación; con --json escribe tel_mesa_v8d.json)"""
import os, sys, json, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); K15=1.5
Q=json.load(open(os.path.join(D,'quads_cine_v2_v8c.json')))
LAP={int(f):np.array(v,float) for f,v in Q['laptop'].items()}; TM={int(f):np.array(v,float) for f,v in Q['tel_mesa'].items()}
def mm(a,b): return np.einsum('ij,j->i',a,b) if np.ndim(b)==1 else np.einsum('ij,jk->ik',a,b)
def aspect(q): return (np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))
AR_L=1.72; AR_P=float(np.median([aspect(TM[f]) for f in range(845,880)]))
CX,CY=640.0,360.0
def Kmat(f): return np.array([[f,0,CX],[0,f,CY],[0,0,1.0]])
def pose(qL,f):
    """pose (R,t) del plano de la laptop (x a lo ancho 0..AR_L, y hacia abajo 0..1, z hacia fuera) en el sistema de la cámara"""
    src=np.array([[0,0],[AR_L,0],[AR_L,1],[0,1]],np.float32); H=cv2.getPerspectiveTransform(src,qL.astype(np.float32)).astype(float)
    M=mm(np.linalg.inv(Kmat(f)),H); s=2.0/(np.linalg.norm(M[:,0])+np.linalg.norm(M[:,1]))
    r1=M[:,0]*s; r2=M[:,1]*s; t=M[:,2]*s
    if t[2]<0: r1,r2,t=-r1,-r2,-t
    r3=np.cross(r1,r2); R=np.stack([r1,r2,r3],1); U,_,Vt=np.linalg.svd(R); R=mm(U,Vt)
    if np.linalg.det(R)<0: R=mm(U*np.array([1,1,-1]),Vt)
    return R,t
def phone_world(p):
    C=p[:3]; Rp,_=cv2.Rodrigues(p[3:6].reshape(3,1)); w=p[6]; h=w/(p[7] if len(p)>7 else AR_P)
    loc=np.array([[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0]])
    return np.stack([C+mm(Rp,l) for l in loc])
def project(Xw,R,t,f):
    Xc=np.stack([mm(R,x)+t for x in Xw]); return np.stack([f*Xc[:,0]/Xc[:,2]+CX,f*Xc[:,1]/Xc[:,2]+CY],1),Xc[:,2]
def resid(p,fr,f,poses):
    out=[]
    for k in fr:
        R,t=poses[k]; q,_=project(phone_world(p),R,t,f); out.append((q-TM[k]).reshape(-1))
    return np.concatenate(out)
def lm(fun,p0,it=80):
    p=p0.copy(); lam=1e-2; r=fun(p); c=(r*r).sum()
    for _ in range(it):
        J=np.zeros((len(r),len(p)))
        for j in range(len(p)):
            d=1e-5*max(1,abs(p[j])); pp=p.copy(); pp[j]+=d; J[:,j]=(fun(pp)-r)/d
        A=np.einsum('ij,ik->jk',J,J); g=np.einsum('ij,i->j',J,r)
        ok=False
        for _ in range(12):
            try: dp=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-9),-g)
            except Exception: lam*=10; continue
            r2=fun(p+dp); c2=(r2*r2).sum()
            if c2<c: p=p+dp; r=r2; c=c2; lam=max(lam/3,1e-9); ok=True; break
            lam*=4
        if not ok: break
    return p,c
def init_phone(k,f,poses,AR0=0.46):
    q=TM[k]; w0=0.40; h0=w0/AR0
    obj=np.array([[-w0/2,-h0/2,0],[w0/2,-h0/2,0],[w0/2,h0/2,0],[-w0/2,h0/2,0]],np.float32)
    ok,rv,tv=cv2.solvePnP(obj,q.astype(np.float32),Kmat(f),None,flags=cv2.SOLVEPNP_IPPE)
    Rc,_=cv2.Rodrigues(rv); tv=tv.reshape(3)
    R,t=poses[k]; Rw=mm(R.T,Rc); Cw=mm(R.T,(tv-t).reshape(3,1)).reshape(3)
    rw,_=cv2.Rodrigues(Rw); return np.concatenate([Cw,rw.reshape(3),[w0],[AR0]])
def fit(fr,f,poses,libre=True):
    p0=init_phone(fr[len(fr)//2],f,poses)
    if not libre: p0=p0[:7]; p0[6]=0.40
    return lm(lambda p:resid(p,fr,f,poses),p0)
def err1080(q,k): return np.linalg.norm((q-TM[k])*K15,axis=1)
if __name__=='__main__':
    print('AR laptop %.2f, AR teléfono %.3f'%(AR_L,AR_P))
    FIT=list(range(880,913)); VAL=list(range(913,925))
    for f in (500,650,800,1000,1300,1700,2400,3500):
        poses={k:pose(LAP[k],f) for k in range(880,945) if k in LAP}
        try: p,c=fit(FIT,f,poses)
        except Exception as e: print(f,'falla',e); continue
        e_fit=np.concatenate([err1080(project(phone_world(p),*poses[k],f)[0],k) for k in FIT]); e_val=np.concatenate([err1080(project(phone_world(p),*poses[k],f)[0],k) for k in VAL])
        print('f=%5d  ajuste: media %.1f px máx %.1f | validación (913–924): media %.1f px máx %.1f | w=%.3f AR=%.3f'%(f,e_fit.mean(),e_fit.max(),e_val.mean(),e_val.max(),p[6],p[7]))
