import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, json, numpy as np, cv2
from trk2 import frames, W, H, FPS
d=json.load(open(sys.argv[1])); t0=float(sys.argv[2]); n=int(sys.argv[3]); every=int(sys.argv[4]); out=sys.argv[5]; cols=int(sys.argv[6])
tiles=[]
for k,a in frames(t0,n):
    if k%every: continue
    im=cv2.cvtColor(a,cv2.COLOR_RGB2BGR).copy(); r=d.get(str(int(round(t0*FPS))+k))
    if r: cv2.polylines(im,[np.array(r['q'],np.int32)],True,(255,255,0),3)
    cv2.putText(im,f"{t0+k/FPS:.2f}s {r['md'] if r else '-'}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,255,255),2)
    tiles.append(cv2.resize(im,(640,360)))
rows=(len(tiles)+cols-1)//cols
while len(tiles)<rows*cols: tiles.append(np.zeros((360,640,3),np.uint8))
sheet=np.vstack([np.hstack(tiles[r*cols:(r+1)*cols]) for r in range(rows)]); cv2.imwrite(out,sheet); print(sheet.shape)
