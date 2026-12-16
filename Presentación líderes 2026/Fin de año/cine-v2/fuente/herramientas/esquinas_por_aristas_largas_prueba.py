import sys, os, json, numpy as np, cv2
sys.path.insert(0,'/Users/alanjasso/Totalplay Repo/Presentación líderes 2026/Fin de año/cine-v2/fuente'); sys.argv=[sys.argv[0]]
import componer_pantallas_v8i as C
S='/private/tmp/claude-501/-Users-alanjasso-Totalplay-Repo/24e8352d-cc03-4698-a406-a286a7e5e7b0/scratchpad/'
def corners_long_edges(m,eps=0.03,end=0.15):
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea); pts=c[:,0,:].astype(np.float32)
    per=cv2.arcLength(c,True); ap=cv2.approxPolyDP(c,eps*per,True)[:,0,:].astype(np.float32); n=len(ap)
    if n<4: return None
    # índice del punto del contorno más cercano a cada vértice
    idx=[int(np.argmin(((pts-v)**2).sum(1))) for v in ap]; N=len(pts)
    edges=[]
    for i in range(n):
        a,b=idx[i],idx[(i+1)%n]; seg=pts[a:b+1] if b>=a else np.vstack([pts[a:],pts[:b+1]])
        L=float(np.hypot(*(ap[(i+1)%n]-ap[i]))); edges.append((L,i,seg))
    top=sorted(edges,key=lambda e:-e[0])[:4]; top=sorted(top,key=lambda e:e[1])
    lines=[]
    for L,i,seg in top:
        k=len(seg); lo,hi=int(k*end),int(k*(1-end)); sel=seg[lo:hi] if hi-lo>=4 else seg
        vx,vy,x0,y0=cv2.fitLine(sel,cv2.DIST_HUBER,0,0.01,0.01).ravel(); lines.append((np.array([x0,y0]),np.array([vx,vy])))
    Q=[]
    for j in range(4):
        (p1,d1),(p2,d2)=lines[j-1],lines[j]; A=np.array([d1,-d2]).T
        if abs(np.linalg.det(A))<1e-3: return None
        k=np.linalg.solve(A,p2-p1); Q.append(p1+k[0]*d1)
    Q=np.array(Q,np.float32)
    # orden TL,TR,BR,BL
    cen=Q.mean(0); ang=np.arctan2(Q[:,1]-cen[1],Q[:,0]-cen[0]); Q=Q[np.argsort(ang)]   # horario desde la izquierda-arriba (ángulos crecientes en y hacia abajo)
    s=Q.sum(1); tl=int(np.argmin(s)); Q=np.roll(Q,-tl,0)
    return Q
if __name__=='__main__':
    corte=os.path.abspath(os.path.join(C.D,'..','corte-base','cine_v2_corte_base_720p.mp4'))
    J=json.load(open(os.path.join(C.D,'tel_mesa_v8i.json'))); tiles=[]; res={}
    for f in (831,833,835,837,839,842,846,852):
        base=C.grab(corte,f/C.FPS); seed=(C.TELM[f]*C.K).astype(np.float32)
        m,fu=C.mascara_pantalla(base,seed)
        q=corners_long_edges(m) if m.sum()>0 else None; res[f]=q
        g=cv2.cvtColor(base,cv2.COLOR_RGB2BGR); x0,y0,x1,y1=1050,600,1320,800; r=g[y0:y1,x0:x1].copy(); r=cv2.resize(r,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC)
        mm=cv2.resize(m[y0:y1,x0:x1],None,fx=2.2,fy=2.2,interpolation=cv2.INTER_NEAREST); cs,_=cv2.findContours(mm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(r,cs,-1,(255,128,0),1)
        if q is not None: cv2.polylines(r,[((q-np.array([x0,y0]))*2.2).astype(np.int32)],True,(0,255,0),1)
        cv2.putText(r,'%d fuga %.2f'%(f,fu),(4,16),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,255,255),1); tiles.append(r)
    cv2.imwrite(S+'corners2.png',np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,8,4)]))
    print({f:(None if q is None else q.round(0).tolist()) for f,q in res.items()})
