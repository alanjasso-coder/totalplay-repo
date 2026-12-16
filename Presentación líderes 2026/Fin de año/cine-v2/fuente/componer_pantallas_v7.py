"""Cine v2 · capa de gráficos v6: pantallas dentro de la escena + «entrar a la pantalla» + capa de textos, sobre el corte base.
Cambios respecto a la v5 (componer_pantallas.py, que se conserva):
 · cuadriláteros v6 (quads_cine_v2_v6.json): lados ajustados al bisel; mesa desde 34.4 s (antes se veían los óvalos vacíos 34.4–36.4 s)
 · «entrar a la pantalla»: en los planos donde la pantalla ya ocupa buena parte del cuadro (laptop 40.35–46.4 y 52.05–57.3 s; teléfono 64.2–66.0 s)
   la cámara «se mete» en la pantalla: se deforma TODO el cuadro con la homografía que lleva la pantalla al rectángulo final y la interfaz se dibuja plana y nítida;
   ya no hay una interfaz nítida pegada sobre un video blando con la geometría de Veo
 · disolvencia B3→B4 (57.72–58.07 s): cada laptop lleva su pantalla con el peso de su toma (antes se veía el doble y un óvalo)
 · teléfono: muesca (notch) dibujada, esquinas redondeadas, bisel; grano y desenfoque ajustados al tamaño en el cuadro
Uso:  python3 -I componer_pantallas_v6.py probe <corte.mp4> <ov_dir> <t1,t2,...> <salida.png>      (hoja de contacto, 960×540 por cuadro)
      python3 -I componer_pantallas_v6.py frame <corte.mp4> <ov_dir> <t1,t2,...> <carpeta_salida>  (cuadros a 1920×1080)
      python3 -I componer_pantallas_v6.py video <corte.mp4> <ov_dir> <salida.mp4>"""
import sys, os, json, time, subprocess, numpy as np, cv2
FF="/opt/homebrew/bin/ffmpeg"; W,H=1920,1080; FPS=24; K=1.5
D=os.path.dirname(os.path.abspath(__file__))
AS=os.path.abspath(os.path.join(D,'..','..','video-corto-40s','fuente','assets','pantallas'))+'/'
Q=json.load(open(os.path.join(D,'quads_cine_v2_v6.json')))
def dd(k): return {int(f):np.array(v) for f,v in Q[k].items()}
LAP,PHO,PH5,TAB,TELM,TABP,LAPB4,C2=[dd(k) for k in ('laptop','telefono','telefono_b5','tableta','tel_mesa','tab_peq','lap_b4','c2')]
def extrapolate(T,last,n,nv=6):
    """prolonga un tramo n cuadros con la velocidad media de los últimos nv"""
    v=(T[last]-T[last-nv])/nv
    for i in range(1,n+1): T[last+i]=T[last]+v*i
extrapolate(LAP,1387,8)          # la laptop de B3 sigue en la disolvencia hasta 58.07 s
def extrapolate_back(T,first,n,nv=20):
    """hacia atrás con la velocidad de los cuadros first…first+nv (el flujo óptico bajo el destello de 34.4–35.0 s deforma los cuadriláteros)"""
    v=(T[first+nv]-T[first])/nv
    for i in range(1,n+1): T[first-i]=T[first]-v*i
for _T in (LAP,TAB,TELM,TABP): extrapolate_back(_T,840,14)
def img(n):
    a=cv2.imread(AS+n,cv2.IMREAD_COLOR); return cv2.cvtColor(a,cv2.COLOR_BGR2RGB).astype(np.float32)/255.0
TX={n:img(n+'.jpg') for n in ('home','s1','s2','s3','s4','home_flow')}
TX.update({n:img('portal_'+n+'.png') for n in ('catalogo','pedidos','facturas','pagos')})
def mips(a,widths):
    return [cv2.resize(a,(w,int(round(a.shape[0]*w/a.shape[1]))),interpolation=cv2.INTER_AREA) for w in widths if w<a.shape[1]]+[a]
MOV_V=mips(img('movil_v.png'),(120,240,480,960)); MOV_H=mips(img('movil_h.png'),(240,480,960,1600,2200))
# ── scroll del teléfono (v7): ventana que baja por la captura larga de la home móvil (movil_*_largo.png, ×3) ──
LONG_H=mips(img('movil_h_largo.png')[:4300],(240,480,960,1600,2200)); LONG_V=mips(img('movil_v_largo.png')[:4300],(120,240,480,960))
FULL_H=(2532,1170); FULL_V=(1170,2532)           # ancho y alto de la ventana visible en px de textura
def eo3(u): u=min(1,max(0,u)); return 1-(1-u)**3                       # salida suave de un gesto de scroll (el dedo suelta y la página frena)
def eio3(u): u=min(1,max(0,u)); return 4*u*u*u if u<.5 else 1-(-2*u+2)**3/2
def scroll_y(t,segs,drift=0.0,t_drift=0.0):
    """segs=[(t0,t1,dy)…]: cada gesto avanza dy px con frenado suave; entre gestos la página queda casi quieta (deriva lenta)"""
    y=drift*max(0.0,t-t_drift)
    for a0,a1,dy in segs:
        if t<=a0: break
        y+=dy*(eo3((t-a0)/(a1-a0)) if t<a1 else 1.0)
    return y
def win(mips_,full,y,blur_px=0.0):
    """recorta la ventana [y, y+alto) de cada nivel de la textura larga, con sub-píxel y desenfoque de movimiento vertical"""
    out=[]
    for m in mips_:
        s=m.shape[1]/full[0]; h=int(round(full[1]*s))
        w_=cv2.warpAffine(m,np.float32([[1,0,0],[0,1,-y*s]]),(m.shape[1],h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        k=int(round(blur_px*s))
        if k>=2: w_=cv2.blur(w_,(1,k|1))
        out.append(w_)
    return out
def _vel(fn,t,dt=0.02): return abs(fn(t+dt)-fn(t-dt))/(2*dt)/FPS      # px de textura por cuadro
SEG_H=[(62.0,63.1,1000),(63.7,64.6,900),(65.2,66.2,800)]               # teléfono en la mano → llena el cuadro (64.2–64.8) → flash 66.0
SEG_V=[(66.5,67.7,1100)]                                               # teléfono vertical sobre el mapa
SEG_C=[(81.4,82.6,600),(83.4,84.6,600)]                                # teléfono de C2 bajo el aro
yh=lambda t: scroll_y(t,SEG_H,30.0,62.0)
yv=lambda t: scroll_y(t,SEG_V,25.0,66.4)
yc=lambda t: scroll_y(t,SEG_C,20.0,81.0)
FLOW=cv2.resize(TX['home_flow'],(1600,int(round(2292*1600/2240))),interpolation=cv2.INTER_AREA)
def aspect(q): return (np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))
AR_B5=float(np.median([aspect(PH5[f]) for f in range(1600,1620)]))
AR_TB=float(np.median([aspect(TAB[f]) for f in range(865,900)])); TB_TEX=TX['home'][:, 420:420+int(round(1000*AR_TB)), :]
AR_TP=float(np.median([aspect(TABP[f]) for f in range(860,882)])); TP_TEX=TX['home'][0:int(round(1600/AR_TP)),:,:]
SCHED_LAP=[(35.8,'home',0),(41.4,'flow',0.6),(47.2,'s1',0.6),(49.0,'s2',0.6),(50.8,'s3',0.6),(52.3,'catalogo',0.30),(53.8,'pedidos',0.28),(55.2,'facturas',0.28),(56.5,'pagos',0.28)]    # (entra a las…, contenido, duración del cruce)
# con la pantalla llenando el cuadro un cruce largo de dos pantallas con texto se ve sucio: en la autogestión el cruce es de ~0.3 s
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def eio(u): u=min(1,max(0,u)); return 4*u*u*u if u<.5 else 1-(-2*u+2)**3/2     # cúbica, igual que eInOut del HTML
def tex_of(name,t):
    if name=='flow': return FLOW[int(round(637*ease((t-41.4)/5.8))):][:1000]
    return TX[name]
def tex_lap(t):
    out=tex_of(SCHED_LAP[0][1],t)
    for ts,nm,xf in SCHED_LAP[1:]:
        u=ease((t-(ts-xf/2))/xf)
        if u>0: out=out*(1-u)+tex_of(nm,t)*u
    return out
tex_ph=lambda t: win(LONG_H,FULL_H,yh(t),0.30*_vel(yh,t))
tex_ph5=lambda t: win(LONG_V,FULL_V,yv(t),0.30*_vel(yv,t))
tex_tb=lambda t: TB_TEX
tex_telm=lambda t: MOV_V
tex_tabp=lambda t: TP_TEX
tex_lapb4=lambda t: TX['pagos']
tex_c2=lambda t: win(LONG_V,FULL_V,yc(t),0.30*_vel(yc,t))
fin=lambda t,a,d: ease((t-a)/d); fout=lambda t,a,d: 1-ease((t-a)/d)
# ── «entrar a la pantalla» ──
def rect(x0,y0,w,h): return np.array([[x0,y0],[x0+w,y0],[x0+w,y0+h],[x0,y0+h]],np.float32)
RECT_L=rect(260,36,1400,875)        # pantalla de la laptop 16:10; debajo queda el tercio inferior para el rótulo
RECT_P=rect(90,138,1740,804)        # teléfono en horizontal 2.164:1
ZL=[(40.35,41.65,45.15,46.40),(52.05,53.20,56.15,57.30)]      # (entra desde, llega, empieza a salir, termina de salir); misma cronología que ZL de cine_v2.html
DRIFT=0.018                         # empuje lento durante la pausa (la pantalla crece 1.8 %)
def zstate(t,seg):
    a,b,c,d=seg
    if t<=a or t>=d: return 0.0
    return eio((t-a)/(b-a)) if t<c else 1-eio((t-c)/(d-c))
def zoom_L(t):
    for seg in ZL:
        s=zstate(t,seg)
        if s>0: return s,seg
    return 0.0,None
def scaled(R,k):
    c=R.mean(0); return ((R-c)*k+c).astype(np.float32)
P_IN,P_OUT,P_END=64.2,64.8,66.40    # el teléfono pasa de la mano al encuadre completo y se mantiene hasta el cambio a B5 (66.4 s); el destello de 66.0 s lo cubre
FLASH=[(66.0,0.9,0.5)]
FLASH2=[(57.70,57.89,58.15,0.75)]    # (inicio, pico, fin, intensidad): cubre el cambio de laptop B3→B4 (disolvencia con doble imagen de 57.75 a 58.05 s)
def flash(out,t):
    for t0,p,d in FLASH:
        a=(p*(1-ease((t-(t0+0.25))/(d-0.25))) if t>=t0+0.25 else p) if t>=t0 else 0
        if a>0.003: out=255-(255-out)*(1-a*np.array([1.0,0.94,0.80],np.float32))
    return out
# ── capas ──
LAYERS=[
  dict(T=LAP,   tex=tex_lap,   a=lambda t: fin(t,34.62,0.30)*fout(t,57.84,0.10), rad=0.010, sc=1.004, gain=0.95, kind='lap'),
  dict(T=PHO,   tex=tex_ph,    a=lambda t: fin(t,60.38,0.3)*fout(t,P_END-0.02,0.02), rad=0.072, sc=1.0,   gain=0.95, kind='pho', notch=True),
  dict(T=TAB,   tex=tex_tb,    a=lambda t: fin(t,34.62,0.30)*fout(t,38.5,0.4),   rad=0.030, sc=1.02,  gain=0.95),
  dict(T=PH5,   tex=tex_ph5,   a=lambda t: fin(t,66.4,0.12)*fout(t,68.1,0.2),    rad=0.075, sc=1.010, gain=0.95),
  dict(T=TELM,  tex=tex_telm,  a=lambda t: fin(t,34.62,0.30)*fout(t,38.45,0.35), rad=0.075, sc=1.0,   gain=0.95),
  dict(T=TABP,  tex=tex_tabp,  a=lambda t: fin(t,34.62,0.30)*fout(t,36.5,0.2),   rad=0.030, sc=1.0,   gain=0.95),
  dict(T=LAPB4, tex=tex_lapb4, a=lambda t: fin(t,57.84,0.10)*fout(t,59.05,0.3),  rad=0.012, sc=1.004, gain=0.95),
  dict(T=C2,    tex=tex_c2,    a=lambda t: fin(t,81.05,0.5)*fout(t,85.5,0.7),    rad=0.07,  sc=0.93,  gain=0.5,  mode='screen'),
]
_cache={}
def glass(h,w,rad,notch=False):
    k=(h,w,rad,notch)
    if k in _cache: return _cache[k]
    y,x=np.mgrid[0:h,0:w].astype(np.float32); xn=x/w; yn=y/h
    r2=((xn-.5)**2+(yn-.5)**2)*2; vig=1-0.10*r2
    band=np.clip(1-np.abs((xn+yn*0.55)-0.62)*5.5,0,1)*0.05
    m=np.zeros((h,w),np.float32); R=int(rad*h)
    cv2.rectangle(m,(R,0),(w-R,h),1,-1); cv2.rectangle(m,(0,R),(w,h-R),1,-1)
    for cx,cy in ((R,R),(w-R,R),(R,h-R),(w-R,h-R)): cv2.circle(m,(cx,cy),R,1,-1)
    nm=np.zeros((h,w),np.float32)
    if notch:                                   # muesca del iPhone en horizontal: a la izquierda, centrada, 3.4 % del ancho × 53 % del alto
        nw=int(0.034*w); y0,y1=int(0.235*h),int(0.765*h); rr=max(2,int(0.011*w))
        cv2.rectangle(nm,(0,y0),(nw-rr,y1),1,-1); cv2.rectangle(nm,(0,y0+rr),(nw,y1-rr),1,-1)
        cv2.circle(nm,(nw-rr,y0+rr),rr,1,-1); cv2.circle(nm,(nw-rr,y1-rr),rr,1,-1)
        nm=cv2.GaussianBlur(nm,(0,0),max(0.6,w*0.0006))
    _cache[k]=(vig[...,None],band[...,None],m,nm[...,None]); return _cache[k]
_rng=np.random.default_rng(7); GRAIN=(_rng.normal(0,1,(6,H,W)).astype(np.float32)*0.011)
def rounded_mask(R,pad,rad):
    m=np.zeros((H,W),np.float32); x0,y0=int(R[0][0]-pad),int(R[0][1]-pad); x1,y1=int(R[2][0]+pad),int(R[2][1]+pad)
    cv2.rectangle(m,(x0+rad,y0),(x1-rad,y1),1,-1,cv2.LINE_AA); cv2.rectangle(m,(x0,y0+rad),(x1,y1-rad),1,-1,cv2.LINE_AA)
    for cx,cy in ((x0+rad,y0+rad),(x1-rad,y0+rad),(x0+rad,y1-rad),(x1-rad,y1-rad)): cv2.circle(m,(cx,cy),rad,1,-1,cv2.LINE_AA)
    return m
def draw_screens(base,f):
    t=f/FPS; out=base.astype(np.float32)
    # 1) laptop: «entrar a la pantalla»; toda la imagen se deforma con la homografía que lleva la pantalla al rectángulo final
    zL,seg=zoom_L(t); qz=None
    if zL>0.001 and f in LAP:
        q=(LAP[f]*K).astype(np.float32); drift=DRIFT*min(1,max(0,(t-seg[1])/(seg[2]-seg[1])))
        qz=(q*(1-zL)+scaled(RECT_L,1+drift)*zL).astype(np.float32)
        Hm=cv2.getPerspectiveTransform(q,qz)
        out=cv2.warpPerspective(out,Hm,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        out=cv2.GaussianBlur(out,(0,0),0.1+2.6*zL)            # profundidad de campo: lo que rodea a la pantalla queda blando
        out=out*(1-0.30*zL)                                    # y algo más oscuro, para que la pantalla mande
    # 2) teléfono: de la mano al encuadre completo (la base se oscurece y se dibuja el bisel)
    eP=ease((t-P_IN)/(P_OUT-P_IN)); qp=None
    if eP>0.001 and t<P_END:
        fq=min(f,1546); q=(PHO[fq]*K).astype(np.float32)
        R=scaled(RECT_P,1+0.020*min(1,max(0,(t-P_OUT)/1.2)))
        qp=(q*(1-eP)+R*eP).astype(np.float32)
        dark=ease((t-P_IN-0.05)/0.5)
        out=out*(1-dark)+cv2.GaussianBlur(out*0.10,(0,0),22)*dark
        ring=rounded_mask(R,26,96); rim=rounded_mask(R,29,99)-ring
        out=out*(1-rim[...,None]*0.5*eP)+np.array([70,62,56],np.float32)*rim[...,None]*0.5*eP
        out=out*(1-ring[...,None]*0.97*eP)+np.array([11,10,13],np.float32)*ring[...,None]*0.97*eP
    for L in LAYERS:
        T=L['T']; mode=L.get('mode','over'); kind=L.get('kind')
        key=min(f,1546) if kind=='pho' else f
        if key not in T: continue
        a=L['a'](t)
        if a<=0.003: continue
        if kind=='lap' and qz is not None: q=qz
        elif kind=='pho' and qp is not None: q=qp
        else: q=(T[key]*K).astype(np.float32)
        c=q.mean(0); q=(c+(q-c)*L['sc']).astype(np.float32)
        tex=L['tex'](t)
        if isinstance(tex,list):
            qw=float(np.hypot(*(q[1]-q[0]))); tex=next((m for m in tex if m.shape[1]>=qw*1.3),tex[-1])
        tex=np.ascontiguousarray(tex); h,w=tex.shape[:2]
        vig,band,m,nm=glass(h,w,L['rad'],L.get('notch',False)); tx=np.clip(tex*vig*L['gain']+band,0,1)
        if L.get('notch'): tx=tx*(1-nm)+np.array([0.035,0.035,0.04],np.float32)*nm
        M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],np.float32),q)
        qw=float(np.hypot(*(q[1]-q[0])))
        wt=cv2.warpPerspective(tx,M,(W,H),flags=cv2.INTER_AREA if qw<w*0.8 else cv2.INTER_LINEAR)
        wm=cv2.warpPerspective(m,M,(W,H),flags=cv2.INTER_LINEAR); wm=cv2.GaussianBlur(wm,(0,0),0.8)
        wt=cv2.GaussianBlur(wt,(0,0),0.40 if qw>1100 else (0.60 if qw>560 else 0.95))     # nitidez acorde al tamaño en el cuadro
        wt=np.clip(wt+GRAIN[f%6][...,None]*(0.45 if qw>1100 else 1.0),0,1)                # grano del clip
        al=(wm*a)[...,None]
        glow=cv2.GaussianBlur(wm*a,(0,0),30)[...,None]*tx.reshape(-1,3).mean(0)
        if mode=='screen':
            out=out*(1-al)+(255-(255-out)*(1-np.clip(wt,0,1)))*al
            continue
        out=out*(1-al)+wt*255*al
        out=out+(255-out)*0.16*glow*(1-al)
    out=flash(out,t)
    for a0,pk,a1,amp in FLASH2:
        if a0<t<a1:
            a=amp*(ease((t-a0)/(pk-a0)) if t<pk else 1-ease((t-pk)/(a1-pk))); out=255-(255-out)*(1-a*np.array([1.0,0.94,0.80],np.float32))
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
    if mode in ('probe','frame'):
        ts=[float(x) for x in sys.argv[4].split(',')]; tiles=[]
        for t in ts:
            f=int(round(t*FPS)); a=draw_screens(grab(corte,f/FPS),f); a=overlay(a,ov,f); bgr=cv2.cvtColor(a,cv2.COLOR_RGB2BGR)
            if mode=='frame':
                os.makedirs(sys.argv[5],exist_ok=True); cv2.imwrite(os.path.join(sys.argv[5],f"t{t:07.3f}.png"),bgr)
            else: tiles.append(cv2.resize(bgr,(960,540),interpolation=cv2.INTER_AREA))
        if mode=='probe':
            cols=2; rows=(len(tiles)+1)//2
            while len(tiles)<rows*cols: tiles.append(np.zeros((540,960,3),np.uint8))
            cv2.imwrite(sys.argv[5],np.vstack([np.hstack(tiles[r*cols:(r+1)*cols]) for r in range(rows)])); print('ok')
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
