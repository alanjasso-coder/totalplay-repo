"""Hoja de cuadros del corte base con rejilla de coordenadas (1280x720) para escoger semillas a mano.
Uso: peek.py <salida.png> <x0,y0,x1,y1|full> <t1,t2,...>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from trk2 import frames, W, H, FPS
out=sys.argv[1]; reg=sys.argv[2]; ts=[float(x) for x in sys.argv[3].split(',')]
x0,y0,x1,y1=(0,0,W,H) if reg=='full' else [int(v) for v in reg.split(',')]
tiles=[]
for t in ts:
    for k,a in frames(t,1):
        im=cv2.cvtColor(a,cv2.COLOR_RGB2BGR).copy()
        for x in range((x0//50)*50,x1+1,50):
            c=(0,255,255) if x%100==0 else (90,90,90); cv2.line(im,(x,0),(x,H),c,1)
            if x%100==0: cv2.putText(im,str(x),(x+2,y0+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,255,0),1)
        for y in range((y0//50)*50,y1+1,50):
            c=(0,255,255) if y%100==0 else (90,90,90); cv2.line(im,(0,y),(W,y),c,1)
            if y%100==0: cv2.putText(im,str(y),(x0+2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,255,0),1)
        cv2.putText(im,f"{t}s",(x0+8,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,200,255),2)
        tiles.append(im[y0:y1,x0:x1])
cols=2 if len(tiles)>1 else 1; rows=(len(tiles)+cols-1)//cols
h,w=tiles[0].shape[:2]; sheet=np.zeros((rows*h,cols*w,3),np.uint8)
for i,t in enumerate(tiles): sheet[(i//cols)*h:(i//cols+1)*h,(i%cols)*w:(i%cols+1)*w]=t
cv2.imwrite(out,sheet); print(sheet.shape)
