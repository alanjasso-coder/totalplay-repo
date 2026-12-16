"""Cine v2 · compone la capa de gráficos (PNG con alfa, de render_cine_v2.mjs) sobre el corte base.
Uso: python3 -I componer_cine_v2.py <corte.mp4> <carpeta_ov/> <salida.mp4>
Escala el corte (720p) a 1080p, mezcla cada cuadro activo con su PNG y codifica H.264 a 24 fps."""
import sys, os, json, time, subprocess, numpy as np
from PIL import Image
FF="/opt/homebrew/bin/ffmpeg"; W,H,FPS=1920,1080,24
corte, ov, salida = sys.argv[1], sys.argv[2], sys.argv[3]
while not os.path.exists(os.path.join(ov,"activos.json")): time.sleep(5)     # espera a que termine el render
activos=set(json.load(open(os.path.join(ov,"activos.json"))))
dec=subprocess.Popen([FF,"-v","error","-i",corte,"-vf",f"scale={W}:{H}:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",salida],stdin=subprocess.PIPE)
f=0; sz=W*H*3
while True:
    b=dec.stdout.read(sz)
    if len(b)<sz: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3)
    if f in activos:
        o=np.asarray(Image.open(os.path.join(ov,f"o{f:04d}.png")).convert("RGBA")).astype(np.float32)
        al=o[...,3:4]/255.0
        a=(a.astype(np.float32)*(1-al)+o[...,:3]*al).clip(0,255).astype(np.uint8)
    enc.stdin.write(np.ascontiguousarray(a).tobytes()); f+=1
enc.stdin.close(); enc.wait(); print("cuadros:",f,"activos:",len(activos))
