import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Seguimiento por flujo óptico (LK) + homografía de un plano rígido (pantalla) a partir de un cuadrilátero semilla.
Uso: trk3.py <t_semilla> <json_lap> <t_ini> <t_fin> <salida.json>   (avanza y retrocede desde la semilla)"""
import json, numpy as np, cv2
from trk2 import frames, W, H, FPS
def track(seq, q0, margin=14):
    """seq: lista de imágenes RGB desde la semilla hacia el sentido deseado (seq[0] = semilla)."""
    out=[np.array(q0,np.float32)]; prev=cv2.cvtColor(seq[0],cv2.COLOR_RGB2GRAY); q=out[0].copy()
    for a in seq[1:]:
        g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[q.astype(np.int32)],255)
        m=cv2.dilate(m,np.ones((2*margin+1,2*margin+1),np.uint8))
        p0=cv2.goodFeaturesToTrack(prev,500,0.005,5,mask=m)
        if p0 is None or len(p0)<12: out.append(q.copy()); prev=g; continue
        p1,st,_=cv2.calcOpticalFlowPyrLK(prev,g,p0,None,winSize=(25,25),maxLevel=4,criteria=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,30,0.01))
        ok=st.ravel()==1
        if ok.sum()<12: out.append(q.copy()); prev=g; continue
        Hm,inl=cv2.findHomography(p0[ok],p1[ok],cv2.RANSAC,1.5)
        if Hm is None or inl.sum()<10: out.append(q.copy()); prev=g; continue
        q=cv2.perspectiveTransform(q.reshape(-1,1,2),Hm).reshape(-1,2); out.append(q.copy()); prev=g
    return out
if __name__=="__main__":
    ts=float(sys.argv[1]); lap=json.load(open(sys.argv[2])); t_ini=float(sys.argv[3]); t_fin=float(sys.argv[4]); outp=sys.argv[5]
    fs=int(round(ts*FPS)); q0=lap[str(fs)]['q']
    n_fwd=int(round((t_fin-ts)*FPS))+1; n_bwd=int(round((ts-t_ini)*FPS))+1
    fw=[a.copy() for k,a in frames(ts,n_fwd)]
    res={}
    for i,q in enumerate(track(fw,q0)): res[fs+i]=q.tolist()
    # hacia atrás: se leen los cuadros [t_ini, ts] y se invierte
    bw=[a.copy() for k,a in frames(t_ini,n_bwd)][::-1]
    for i,q in enumerate(track(bw,q0)): res[fs-i]=q.tolist()
    json.dump({str(k):{"q":v,"md":"lk","sc":1} for k,v in sorted(res.items())},open(outp,'w')); print("quads",len(res))
