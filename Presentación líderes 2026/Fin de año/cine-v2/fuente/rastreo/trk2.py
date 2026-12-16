"""Rastrea el cuadrilátero de la pantalla (laptop/teléfono) del corte base. Salida: JSON {frame_global: [[x,y]*4]} en 1280x720, orden tl,tr,br,bl."""
import sys, json, subprocess, numpy as np, cv2
CUT="/Users/alanjasso/Totalplay Repo/Presentación líderes 2026/Fin de año/cine-v2/corte-base/cine_v2_corte_base_720p.mp4"
FF="/opt/homebrew/bin/ffmpeg"; W,H=1280,720; FPS=24
def frames(t0,n):
    p=subprocess.Popen([FF,"-v","error","-ss",f"{t0}","-i",CUT,"-frames:v",str(n),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    for k in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield k, np.frombuffer(b,np.uint8).reshape(H,W,3)
    p.stdout.close(); p.kill()
def order(q):
    q=np.array(q,float); s=q.sum(1); d=q[:,0]-q[:,1]
    return [q[np.argmin(s)],q[np.argmax(d)],q[np.argmax(s)],q[np.argmin(d)]]
def quad_of(cnt_pts):
    hull=cv2.convexHull(cnt_pts)
    peri=cv2.arcLength(hull,True)
    for eps in (0.01,0.02,0.03,0.05,0.08):
        ap=cv2.approxPolyDP(hull,eps*peri,True)
        if len(ap)==4: return order(ap.reshape(-1,2))
    r=cv2.minAreaRect(hull); return order(cv2.boxPoints(r))
def cands(a, mode):
    s=cv2.resize(a,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(int)
    mn=s.min(2); mx=s.max(2); sat=mx-mn
    if mode=='cream': m=(mn>185)&(sat<75)
    elif mode=='dark': m=((mx>=45)&(mx<=150)&(sat<34))|((mx>=190)&(sat<95)&(mn>140))
    elif mode=='phone': m=(mn>120)&(sat<95)&(mx>190)
    m=m.astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    out=[]
    for c in sorted(cs,key=cv2.contourArea,reverse=True)[:4]:
        if cv2.contourArea(c)<600: continue
        q=np.array(quad_of(c))*2.0
        out.append((cv2.contourArea(c)*4,q))
    return out
def iou(q1,q2):
    m1=np.zeros((H,W),np.uint8); m2=np.zeros((H,W),np.uint8)
    cv2.fillPoly(m1,[np.array(q1,np.int32)],1); cv2.fillPoly(m2,[np.array(q2,np.int32)],1)
    u=(m1|m2).sum(); return (m1&m2).sum()/u if u else 0
if __name__=="__main__":
    t0=float(sys.argv[1]); n=int(sys.argv[2]); modes=sys.argv[3].split(','); out=sys.argv[4]; seed=json.loads(sys.argv[5]) if len(sys.argv)>5 else None
    res={}; prev=np.array(seed,float) if seed else None
    for k,a in frames(t0,n):
        best=None
        for md in modes:
            for area,q in cands(a,md):
                sc=iou(prev,q) if prev is not None else area
                if best is None or sc>best[0]: best=(sc,q,md)
        if best is not None and (prev is None or best[0]>0.35):
            prev=best[1]; res[int(round(t0*FPS))+k]={"q":best[1].tolist(),"md":best[2],"sc":float(best[0])}
        else: res[int(round(t0*FPS))+k]=None
    json.dump(res,open(out,'w')); print("frames",len(res),"ok",sum(1 for v in res.values() if v))
