"""Cine v2 · corte base de 120 s (24 fps, 1280x720, sin gráficos ni audio).
Uso: python3 -I armar_corte.py ../corte-base/cine_v2_corte_base_720p.mp4  (requiere numpy y pillow; ffmpeg en /opt/homebrew/bin)
Mapa: A4b 0-34 s (sin el escaparate repetido, estirado 1.0635x, + retención con destello) · B 34-66 (logo tapado) · B5 66-72 · C 72-100 · D 100-120.
Destellos de empalme (screen): 9.15 s (copa -> tablet), 25.3 s (corte del escaparate), 109.05 s (salón -> terraza).
"""
import sys, os, subprocess, numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from logo_patch import patch
from PIL import Image
FF="/opt/homebrew/bin/ffmpeg"
C=os.path.join(AQUI,"..","bloques-A4b-B-C-D")+"/"
W,H,FPS=1280,720,24
OUT=sys.argv[1]
A,B,B5,CC,D=[C+n for n in ("CV2_A4b_02e587a1.mp4","CV2_B_fecb2c3f.mp4","CV2_B5_b6b3235d_1080p.mp4","CV2_C_5597f049.mp4","CV2_D_80d83fc5.mp4")]
SLOW=787/740.0            # A4b sin el escaparate repetido (740 cuadros) -> 787 cuadros
def dec(clip, ss, t, speed, n):
    """n cuadros exactos (recorta o repite el último)."""
    vf=f"setpts=PTS*{speed:.6f},fps={FPS},scale={W}:{H}:flags=lanczos"
    p=subprocess.Popen([FF,"-v","error","-ss",f"{ss}","-t",f"{t}","-i",clip,"-vf",vf,"-an","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    k=0; last=None; sz=W*H*3
    while k<n:
        b=p.stdout.read(sz)
        if len(b)<sz: break
        last=np.frombuffer(b,np.uint8).reshape(H,W,3); k+=1; yield last
    p.stdout.close(); p.kill(); p.wait()
    while k<n:
        k+=1; yield last
# ---------- blooms ----------
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
GOLD=np.array([1.0,0.82,0.45],np.float32)
def bloom(arr, env, P, cx=0.5, cy=0.45, R=0.9):
    if env<=0.003: return arr
    r=np.sqrt(((xx-cx*W)/(R*W))**2+((yy-cy*H)/(R*W))**2)
    g=np.clip(1-r,0,1)**1.3
    b=(P*env*(0.25+0.75*g))[...,None]*GOLD[None,None,:]
    a=arr.astype(np.float32)/255.0
    o=1-(1-a)*(1-np.clip(b,0,1))
    return (o*255).astype(np.uint8)
def bump(t,c,hw):
    d=abs(t-c)
    return float(np.cos(np.pi/2*d/hw)**2) if d<hw else 0.0
T_CUT=570*SLOW/FPS                # tiempo global del empalme del escaparate (≈25.3 s)
EV=[(9.15,0.50,0.65),(T_CUT,0.40,0.95),(109.05,0.50,0.75)]
def apply_blooms(arr,t):
    for c,hw,P in EV:
        e=bump(t,c,hw)
        if e>0: arr=bloom(arr,e,P)
    return arr
# ---------- armado ----------
enc=subprocess.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
idx=0
def emit(arr):
    global idx
    enc.stdin.write(np.ascontiguousarray(arr).tobytes()); idx+=1
N1=round(570*SLOW); N2=787-N1
last=None
for a in dec(A,0,23.75,SLOW,N1):     emit(apply_blooms(a,idx/FPS))
for a in dec(A,24.917,7.083,SLOW,N2):
    last=a; emit(apply_blooms(a,idx/FPS))
assert idx==787, idx
# retención del último cuadro con zoom lento y subida de brillo hacia el destello de B
HOLD=29
base=Image.fromarray(last)
for k in range(HOLD):
    s=1.0+0.05*(k/(HOLD-1))
    cw,ch=W/s,H/s; x0=(W-cw)/2; y0=(H-ch)/2
    im=np.asarray(base.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch)))
    env=((k+1)/HOLD)**1.4
    emit(bloom(im,env,0.9,0.45,0.5))
assert idx==816, idx
# B con el logo cubierto (34 -> 66 s) y bloom que se disipa en los primeros 0.5 s
for i,a in enumerate(dec(B,0,32,1.0,768)):
    a=patch(a,i/FPS)
    if i<12: a=bloom(a,0.7*(1-i/12.0)**1.5,0.9,0.45,0.5)
    emit(a)
for a in dec(B5,0,6,1.0,144): emit(a)
assert idx==816+912, idx
for a in dec(CC,0,28,1.0,672): emit(a)
for a in dec(D,0,20,1.0,480):
    emit(apply_blooms(a,idx/FPS))
enc.stdin.close(); enc.wait()
print("cuadros escritos:",idx,"=",idx/FPS,"s")
