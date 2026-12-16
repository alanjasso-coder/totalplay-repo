import numpy as np
KEYS=[(0.20,1007,455),(0.50,1009,451),(0.75,1011,436),(1.00,1016,429),(1.25,1025,426),(1.50,1039,425),
      (1.75,1056,426),(2.00,1076,424),(2.25,1100,423),(2.50,1126,421),(2.75,1157,425),(3.00,1192,427),
      (3.25,1239,425),(3.50,1290,425),(3.70,1330,425)]
T0,T1=KEYS[0][0],KEYS[-1][0]
KT=np.array([k[0] for k in KEYS]);KX=np.array([k[1] for k in KEYS]);KY=np.array([k[2] for k in KEYS])
HW,HH=20,26
_rng=np.random.default_rng(7)
def patch(arr,t):
    """arr: HxWx3 uint8 (720x1280). Tapa el logo con el color de la tapa de la laptop."""
    if t<T0 or t>T1: return arr
    cx=float(np.interp(t,KT,KX)); cy=float(np.interp(t,KT,KY))
    H,W,_=arr.shape
    f=arr.astype(np.float32)
    # color de la tapa: muestras a la izquierda, arriba-izquierda y abajo-izquierda del logo
    pts=[(cx-44,cy),(cx-44,cy-30),(cx-44,cy+30),(cx+44,cy),(cx,cy-52),(cx,cy+46)]
    cols=[]
    for (px,py) in pts:
        x=int(round(px)); y=int(round(py))
        if 6<=x<W-6 and 6<=y<H-6:
            cols.append(f[y-4:y+5,x-4:x+5].reshape(-1,3).mean(0))
    fill=np.median(np.array(cols),axis=0)
    y0=max(0,int(cy-HH*1.6)); y1=min(H,int(cy+HH*1.6)+1); x0=max(0,int(cx-HW*1.6)); x1=min(W,int(cx+HW*1.6)+1)
    if x0>=x1 or y0>=y1: return arr
    yy,xx=np.mgrid[y0:y1,x0:x1]
    n=np.sqrt(((xx-cx)/HW)**2+((yy-cy)/HH)**2)
    m=np.clip((1.35-n)/0.5,0,1)[...,None]
    noise=_rng.normal(0,1.6,(y1-y0,x1-x0,1)).astype(np.float32)
    patch_=fill[None,None,:]+noise
    f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+patch_*m
    return np.clip(f,0,255).astype(np.uint8)
