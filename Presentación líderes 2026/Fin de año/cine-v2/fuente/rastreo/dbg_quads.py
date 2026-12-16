"""Dibuja los cuadriláteros de quads_cine_v2.json sobre el corte base. Uso: dbg_quads.py <salida.png> <t1,t2,...> [claves,separadas,por,coma]"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from trk2 import frames, W, H, FPS
Q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','quads_cine_v2.json')))
ts=[float(x) for x in sys.argv[2].split(',')]; keys=sys.argv[3].split(',') if len(sys.argv)>3 else list(Q)
cols={'laptop':(0,255,0),'telefono':(0,255,255),'telefono_b5':(255,0,255),'tableta':(255,255,0),'tel_mesa':(0,128,255),'tab_peq':(255,128,0),'lap_b4':(0,255,128),'c2':(128,0,255)}
tiles=[]
for t in ts:
    f=int(round(t*FPS))
    for k,a in frames(t,1):
        im=cv2.cvtColor(a,cv2.COLOR_RGB2BGR).copy()
        for key in keys:
            if str(f) in Q[key]:
                q=np.array(Q[key][str(f)]).astype(np.int32); cv2.polylines(im,[q],True,cols.get(key,(255,255,255)),3); cv2.putText(im,key,tuple(q[0]),cv2.FONT_HERSHEY_SIMPLEX,0.8,cols.get(key,(255,255,255)),2)
        cv2.putText(im,f"{t}s",(10,40),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,200,255),3); tiles.append(cv2.resize(im,(W//2,H//2)))
cols_n=3; rows=(len(tiles)+cols_n-1)//cols_n
sh=np.zeros((rows*H//2,cols_n*W//2,3),np.uint8)
for i,t in enumerate(tiles): sh[(i//cols_n)*H//2:(i//cols_n+1)*H//2,(i%cols_n)*W//2:(i%cols_n+1)*W//2]=t
cv2.imwrite(sys.argv[1],sh); print(sh.shape)
