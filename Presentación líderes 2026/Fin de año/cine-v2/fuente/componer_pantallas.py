"""Cine v2 · fase B: pantallas dentro de la escena (con seguimiento) + capa de textos, sobre el corte base.
Uso:  python3 -I componer_pantallas.py probe <corte.mp4> <ov_dir> <t1,t2,...> <salida.png>   (cuadros sueltos, hoja de contacto)
      python3 -I componer_pantallas.py video <corte.mp4> <ov_dir> <salida.mp4>
Las pantallas (texturas) y el horario están al inicio: cambiar el contenido de una pantalla = editar SCHED_* sin regenerar clips."""
import sys, os, json, time, subprocess, numpy as np, cv2
FF="/opt/homebrew/bin/ffmpeg"; W,H=1920,1080; FPS=24; K=1.5
D=os.path.dirname(os.path.abspath(__file__))
AS=os.path.abspath(os.path.join(D,'..','..','video-corto-40s','fuente','assets','pantallas'))+'/'
Q=json.load(open(os.path.join(D,'quads_cine_v2.json')))
LAP={int(k):np.array(v) for k,v in Q['laptop'].items()}; PHO={int(k):np.array(v) for k,v in Q['telefono'].items()}
PH5={int(k):np.array(v) for k,v in Q['telefono_b5'].items()}; TAB={int(k):np.array(v) for k,v in Q['tableta'].items()}
TELM={int(k):np.array(v) for k,v in Q['tel_mesa'].items()}; TABP={int(k):np.array(v) for k,v in Q['tab_peq'].items()}; LAPB4={int(k):np.array(v) for k,v in Q['lap_b4'].items()}; C2={int(k):np.array(v) for k,v in Q['c2'].items()}
def img(n):
    a=cv2.imread(AS+n,cv2.IMREAD_COLOR); return cv2.cvtColor(a,cv2.COLOR_BGR2RGB).astype(np.float32)/255.0
TX={n:img(n+'.jpg') for n in ('home','s1','s2','s3','s4','home_flow')}
TX.update({n:img('portal_'+n+'.png') for n in ('catalogo','pedidos','facturas','pagos')})     # pantallas ilustrativas de autogestión (render_portal.mjs)
def mips(a,widths):
    """misma textura a varios anchos (ascendente): evita el aliasing al encoger mucho una captura grande"""
    return [cv2.resize(a,(w,int(round(a.shape[0]*w/a.shape[1]))),interpolation=cv2.INTER_AREA) for w in widths if w<a.shape[1]]+[a]
MOV_V=mips(img('movil_v.png'),(120,240,480,960)); MOV_H=mips(img('movil_h.png'),(240,480,960,1600))      # Shop en el móvil: vertical 390×844 y horizontal 844×390
FLOW=cv2.resize(TX['home_flow'],(1600,int(round(2292*1600/2240))),interpolation=cv2.INTER_AREA)        # 1600 x 1637
# aspecto del teléfono (mediana de los cuadriláteros 61.5–64 s) → recorte del banner del home
def aspect(q): return (np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))
AR_PH=float(np.median([aspect(PHO[f]) for f in range(1476,1536)]))
PH_TEX=TX['home'][0:int(round(1600/AR_PH)),:,:]
# ── horario de contenido (s globales) ──
SCHED_LAP=[(35.8,'home'),(41.4,'flow'),(47.2,'s1'),(49.0,'s2'),(50.8,'s3'),(52.4,'catalogo'),(53.8,'pedidos'),(55.2,'facturas'),(56.5,'pagos')]    # cada contenido entra a esa hora, fundido de 0.6 s
XF=0.6
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def tex_of(name,t):
    if name=='flow': return FLOW[int(round(637*ease((t-41.4)/5.8))):][:1000]
    return TX[name]
def tex_lap(t):
    cur=SCHED_LAP[0][1]; out=tex_of(cur,t)
    for i in range(1,len(SCHED_LAP)):
        ts,nm=SCHED_LAP[i]; u=ease((t-(ts-XF/2))/XF)
        if u>0: out=out*(1-u)+tex_of(nm,t)*u
    return out
def tex_ph(t): return MOV_H      # teléfono horizontal en la mano (61–66 s): home móvil real
AR_B5=float(np.median([aspect(PH5[f]) for f in range(1600,1620)]))      # teléfono vertical (≈0.5)
_w=int(round(1000*AR_B5)); PH5_TEX=TX['home'][:, 250:250+_w, :]                  # recorte vertical del home: televisor del banner
def tex_ph5(t): return MOV_V     # teléfono vertical sobre el mapa (66.4–68.3 s)
AR_TB=float(np.median([aspect(TAB[f]) for f in range(865,900)]))                  # tableta de la mesa (≈1.0)
TB_TEX=TX['home'][:, 420:420+int(round(1000*AR_TB)), :]
def tex_tb(t): return TB_TEX
def tex_telm(t): return MOV_V
AR_TP=float(np.median([aspect(TABP[f]) for f in TABP])); TP_TEX=TX['home'][0:int(round(1600/AR_TP)),:,:]           # tableta pequeña de la mesa
def tex_tabp(t): return TP_TEX
def tex_lapb4(t): return TX['pagos']
def tex_c2(t): return MOV_V
fin=lambda t,a,d: ease((t-a)/d); fout=lambda t,a,d: 1-ease((t-a)/d)
LAYERS=[  # (quads, textura(t), alfa(t), radio de esquina/alto, escala del cuadrilátero, brillo)
  (LAP, tex_lap, lambda t: fin(t,35.8,0.6)*fout(t,57.35,0.45), 0.010, 1.012, 0.95),
  (PHO, tex_ph,  lambda t: fin(t,60.38,0.3)*fout(t,65.97,0.03), 0.075, 1.010, 0.95),
  (TAB, tex_tb,  lambda t: fin(t,35.9,0.5)*fout(t,38.5,0.4), 0.03, 1.02, 0.95),
  (PH5, tex_ph5, lambda t: fin(t,66.4,0.12)*fout(t,68.1,0.2), 0.075, 1.010, 0.95),
  (TELM, tex_telm, lambda t: fin(t,35.85,0.3)*fout(t,38.45,0.35), 0.075, 1.0, 0.95),
  (TABP, tex_tabp, lambda t: fin(t,35.85,0.2)*fout(t,36.5,0.2), 0.03, 1.0, 0.95),
  (LAPB4, tex_lapb4, lambda t: fin(t,57.95,0.3)*fout(t,59.05,0.3), 0.012, 0.99, 0.95),
  (C2, tex_c2, lambda t: fin(t,81.05,0.5)*fout(t,85.5,0.7), 0.07, 0.93, 0.5, 'screen'),     # el aro dorado del clip queda por encima: mezcla «pantalla»
]
FLASH=[(66.0,0.9,0.5)]          # destello cálido en el corte B4→B5 (66.0 s): cubre el cierre sobre la pantalla vacía antes de que aparezca el teléfono vertical
def flash(out,t):
    for t0,p,d in FLASH:
        a=(p*(1-ease((t-(t0+0.25))/(d-0.25))) if t>=t0+0.25 else p) if t>=t0 else 0
        if a>0.003: out=255-(255-out)*(1-a*np.array([1.0,0.94,0.80],np.float32))
    return out
_cache={}
def glass(h,w,rad):
    k=(h,w,rad)
    if k in _cache: return _cache[k]
    y,x=np.mgrid[0:h,0:w].astype(np.float32); xn=x/w; yn=y/h
    r2=((xn-.5)**2+(yn-.5)**2)*2; vig=1-0.10*r2                                  # viñeta suave
    band=np.clip(1-np.abs((xn+yn*0.55)-0.62)*5.5,0,1)*0.05                         # destello diagonal tenue de cristal
    m=np.zeros((h,w),np.float32); R=int(rad*h)
    cv2.rectangle(m,(R,0),(w-R,h),1,-1); cv2.rectangle(m,(0,R),(w,h-R),1,-1)
    for cx,cy in ((R,R),(w-R,R),(R,h-R),(w-R,h-R)): cv2.circle(m,(cx,cy),R,1,-1)
    _cache[k]=(vig[...,None],band[...,None],m); return _cache[k]
def draw_screens(base,f):
    t=f/FPS; out=base.astype(np.float32)
    for T,texf,af,rad,sc,gain,*mo in LAYERS:
        mode=mo[0] if mo else 'over'
        if f not in T: continue
        a=af(t)
        if a<=0.003: continue
        q=T[f]*K
        if T is PHO and f>=1556:
            w=ease((f/FPS-64.65)/0.55); qc=np.array([[-80,-10],[1360,-10],[1360,730],[-80,730]],np.float64)*K; q=q*(1-w)+qc*w
        c=q.mean(0); q=(c+(q-c)*sc).astype(np.float32)
        tex=texf(t)
        if isinstance(tex,list):                                           # cadena de mipmaps: el primero con ancho suficiente
            qw=float(np.hypot(*(q[1]-q[0]))); tex=next((m for m in tex if m.shape[1]>=qw*1.3),tex[-1])
        tex=np.ascontiguousarray(tex); h,w=tex.shape[:2]
        vig,band,m=glass(h,w,rad); tx=np.clip(tex*vig*gain+band,0,1)
        M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],np.float32),q)
        wt=cv2.warpPerspective(tx,M,(W,H),flags=cv2.INTER_AREA if (q[1][0]-q[0][0])<w*0.8 else cv2.INTER_LINEAR)
        wm=cv2.warpPerspective(m,M,(W,H),flags=cv2.INTER_LINEAR); wm=cv2.GaussianBlur(wm,(0,0),0.8)
        wt=cv2.GaussianBlur(wt,(0,0),0.55)
        al=(wm*a)[...,None]
        glow=cv2.GaussianBlur(wm*a,(0,0),30)[...,None]*tx.reshape(-1,3).mean(0)                   # la pantalla alumbra el entorno
        if mode=='screen':
            out=out*(1-al)+(255-(255-out)*(1-np.clip(wt,0,1)))*al                       # el contenido se suma a la luz del clip (aro) sin taparla
            continue
        out=out*(1-al)+wt*255*al
        out=out+(255-out)*0.16*glow*(1-al)
    out=flash(out,t)
    return np.clip(out,0,255).astype(np.uint8)
def overlay(a,ov,f):
    p=os.path.join(ov,f"o{f:04d}.png")
    if not os.path.exists(p): return a
    o=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if o is None or o.shape[2]<4: return a
    al=o[...,3:4].astype(np.float32)/255.0; rgb=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2RGB).astype(np.float32)
    return np.clip(a*(1-al)+rgb*al,0,255).astype(np.uint8)
def grab(corte,t):
    p=subprocess.run([FF,"-v","error","-ss",f"{t:.4f}","-i",corte,"-frames:v","1","-vf",f"scale={W}:{H}:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(H,W,3)
if __name__=="__main__":
    mode,corte,ov=sys.argv[1],sys.argv[2],sys.argv[3]
    if mode=='probe':
        ts=[float(x) for x in sys.argv[4].split(',')]; tiles=[]
        for t in ts:
            f=int(round(t*FPS)); a=draw_screens(grab(corte,f/FPS),f); a=overlay(a,ov,f)
            tiles.append(cv2.resize(cv2.cvtColor(a,cv2.COLOR_RGB2BGR),(960,540),interpolation=cv2.INTER_AREA))
        cols=2; rows=(len(tiles)+1)//2
        while len(tiles)<rows*cols: tiles.append(np.zeros((540,960,3),np.uint8))
        cv2.imwrite(sys.argv[5],np.vstack([np.hstack(tiles[r*cols:(r+1)*cols]) for r in range(rows)])); print('ok',AR_PH)
    else:
        sal=sys.argv[4]
        while not os.path.exists(os.path.join(ov,"activos.json")): time.sleep(5)
        dec=subprocess.Popen([FF,"-v","error","-i",corte,"-vf",f"scale={W}:{H}:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
        enc=subprocess.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",sal],stdin=subprocess.PIPE)
        f=0; sz=W*H*3
        while True:
            b=dec.stdout.read(sz)
            if len(b)<sz: break
            a=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); a=draw_screens(a,f); a=overlay(a,ov,f)
            enc.stdin.write(np.ascontiguousarray(a).tobytes()); f+=1
            if f%240==0: print('cuadro',f,flush=True)
        enc.stdin.close(); enc.wait(); print('cuadros',f)
