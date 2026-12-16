import sys, os, json, numpy as np, cv2
sys.path.insert(0,'/Users/alanjasso/Totalplay Repo/Presentación líderes 2026/Fin de año/cine-v2/fuente'); sys.path.insert(0,'/private/tmp/claude-501/-Users-alanjasso-Totalplay-Repo/24e8352d-cc03-4698-a406-a286a7e5e7b0/scratchpad'); sys.argv=[sys.argv[0]]
import componer_pantallas_v8i as C
from corners2 import corners_long_edges
S='/private/tmp/claude-501/-Users-alanjasso-Totalplay-Repo/24e8352d-cc03-4698-a406-a286a7e5e7b0/scratchpad/'
corte=os.path.abspath(os.path.join(C.D,'..','corte-base','cine_v2_corte_base_720p.mp4'))
def gray(f): return cv2.GaussianBlur(cv2.cvtColor(C.grab(corte,f/C.FPS),cv2.COLOR_RGB2GRAY),(0,0),1.0).astype(np.float32)
F0=840; base=C.grab(corte,F0/C.FPS); m,fu=C.mascara_pantalla(base,(C.TELM[F0]*C.K).astype(np.float32)); Q={F0:corners_long_edges(m)}; print('840',Q[F0].round(1).tolist(),'fuga',fu)
G={f:gray(f) for f in range(822,F0+1)}
MODE=cv2.MOTION_HOMOGRAPHY
for f in range(F0-1,821,-1):
    q=Q[f+1]; x0,y0=np.maximum(q.min(0)-25,0).astype(int); x1,y1=np.minimum(q.max(0)+25,[1920,1080]).astype(int)
    tpl=G[f+1][y0:y1,x0:x1]; inp=G[f][y0:y1,x0:x1]; W=np.eye(3,dtype=np.float32)
    # máscara: solo el interior ampliado del teléfono (evita seguir la bruma): cuadrilátero dilatado
    mk=np.zeros(tpl.shape,np.uint8); cv2.fillConvexPoly(mk,(q-np.array([x0,y0])).astype(np.int32),255); mk=cv2.dilate(mk,np.ones((15,15),np.uint8))
    try: cc,W=cv2.findTransformECC(tpl,inp,W,MODE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),mk,5)
    except cv2.error as e: print(f,'ECC falló'); cc=0; W=np.eye(3,dtype=np.float32)
    qr=(q-np.array([x0,y0])).astype(np.float32); pts=np.hstack([qr,np.ones((4,1),np.float32)])@W.T; qn=pts[:,:2]/pts[:,2:3]+np.array([x0,y0]); Q[f]=qn.astype(np.float32)
    print(f,'cc %.3f'%cc,np.round(qn.mean(0),1).tolist())
json.dump({int(k):v.round(2).tolist() for k,v in Q.items()},open(S+'track2.json','w'))
tiles=[]
for f in (840,838,836,834,832,830,828,826):
    g=cv2.cvtColor(C.grab(corte,f/C.FPS),cv2.COLOR_RGB2BGR); x0,y0,x1,y1=1050,600,1320,800; r=cv2.resize(g[y0:y1,x0:x1],None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC)
    cv2.polylines(r,[((Q[f]-np.array([x0,y0]))*2.2).astype(np.int32)],True,(0,255,0),1); cv2.putText(r,str(f),(4,16),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,255,255),1); tiles.append(r)
cv2.imwrite(S+'track2.png',np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,8,4)]))
