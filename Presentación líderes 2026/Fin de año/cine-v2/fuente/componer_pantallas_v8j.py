"""Cine v2 · capa de gráficos v8e (sobre la v8d: componer_pantallas_v8d.py se conserva).
Cambio de la v8e: la ventana de la página del teléfono de la mesa toma en cada cuadro la proporción aparente de su pantalla (ver ar_tel / tex_telm), en vez de un recorte fijo de 0.883:1 que estiraba la interfaz hasta 1.6× al acercarse la cámara.
Cambio de la v8f: la pantalla del teléfono de la mesa deja de mostrar interfaz legible: es un degradado liso morado→rojo del Shop (pantalla encendida), con más resplandor sobre el soporte y la mesa. Sin líneas ni texto no hay nada que se vea torcido (ver pantalla_encendida, tex_telm y gl en LAYERS).
Cambio de la v8h: el teléfono de la mesa ya no se dibuja con el cuadrilátero medido (en 832–844 sobresalía de la pantalla real) sino con la máscara de su pantalla, medida por color en cada cuadro (relleno por inundación desde el centro: para en el bisel); la pantalla se oscurece como un vidrio apagado con reflejo (ver mascara_pantalla y la capa kind='mask').
Cambio de la v8i: (1) el teléfono de la mesa vuelve a mostrar la home móvil del Shop, pegada a las cuatro esquinas de su pantalla real (esquinas ajustadas por rectas sobre la máscara medida por color: esquinas_mascara, tel_mesa_v8i.json) y recortada con esa máscara; (2) la home de la laptop sigue activa hasta los 49 s y baja hasta el banner verde «Navidad en Totalplay Shop» del prototipo de Figma (empalmado en la captura en vivo, justo después de «Tendencias del momento»; todo lo demás es el sitio en vivo); la landing de sellers entra después (49.25 s).
Cambio de la v8j: (1) el teléfono de la mesa lleva la home desde el mismo instante que las demás pantallas (34.62 s): las esquinas de 826 a 839 se siguen hacia atrás con ECC (homografía) desde un cuadro limpio (840), porque la máscara por color falla bajo la bruma; de 840 a 925 salen de la máscara con las 4 aristas más largas del contorno (esquinas_mascara) y desde 926, cuando la pantalla sale del cuadro, de los bordes visibles de la v8d; el recorte de 826–839 es el cuadrilátero redondeado. (2) El banner verde de Figma se empalma entre las categorías y «Tendencias del momento» y la laptop lo muestra desde los 43 s; la landing de sellers entra a los 48 s.
(texto de la v8d a continuación)
Cine v2 · capa de gráficos v8d (sobre la v8c: componer_pantallas_v8c.py se conserva).
Cambios de la v8d (revisión del 15 dic, teléfono de la mesa a 38.5–39.4 s: la textura quedaba corta y «flotando» sobre un teléfono desenfocado):
 · cuadrilátero del teléfono de la mesa (cuadros 906–946) medido sobre los bordes visibles (ajustar_tel_mesa_v8d.py → tel_mesa_v8d.json) en vez de extrapolado
 · desenfoque de profundidad de campo en esa textura, igual al que gana el teléfono real al pasar la cámara (σ extra hasta ~7.6 px de 1080p)
 · el desvanecimiento de la textura espera a que la pantalla salga del cuadro (39.14–39.24 s)
(texto de la v8c a continuación)
Cine v2 · capa de gráficos v8c (sobre la v8b: componer_pantallas_v8.py se conserva).
Cambios de la v8c (revisión del 15 dic, 6 capturas):
 · cuadriláteros v8c (quads_cine_v2_v8c.json, estabilizar_v8c.py): sin el salto de 58.04 s de la laptop B4, que ahora sigue su borde derecho medido hasta salir del cuadro (59.9 s)
 · mipmaps con mezcla trilineal y nitidez/grano continuos en función del tamaño (antes saltaban de nivel y «tintineaban» al crecer la pantalla)
 · el scroll de los gestos arranca con velocidad 0 (antes empezaba a 3× la velocidad media: un tirón)
 · cierre largo hasta 125 s: el video se desenfoca y oscurece en un fondo de cierre (119.1–120.4 s), con el último cuadro retenido hasta 125 s; los textos y el logo salen de cine_v2.html
Uso:  igual que la v8, con  python3 -I componer_pantallas_v8c.py video <corte.mp4> <ov_dir> <salida.mp4> [f0 f1]   (los cuadros van de 0 a 3000)
(texto de la v8 a continuación)
Cine v2 · capa de gráficos v8: pantallas dentro de la escena + «entrar a la pantalla» + capa de textos, sobre el corte base.
Cambios respecto a la v7 (componer_pantallas_v7.py, que se conserva):
 · cuadriláteros v8 (quads_cine_v2_v8.json, armar_quads_v8.py): la pantalla clara de cada dispositivo se segmenta cuadro por cuadro y se ajusta una recta a cada lado.
   Mesa (34.4–38.9 s): la tableta, el teléfono y la tableta pequeña iban corridos 20–30 px y la interfaz no llenaba la pantalla.
   Teléfono en la mano: ahora desde que se enciende la pantalla (60.1 s; antes iba sin cubrir hasta 60.4 s y los óvalos se veían) y con los lados exactos
 · contenido del Shop coherente en todos los dispositivos (misma home del 14 dic con el slide «Ninja») y a la proporción de cada pantalla:
   laptop 1.72:1, tableta 1.03:1, tableta pequeña 1.33:1 (capturas de la vista de tableta del Shop), teléfonos verticales; la laptop ya no se estira
 · se quitan las pantallas del portal de sellers que no existen (catálogo, pedidos, facturas, pagos): ahora landing de sellers (Figma, con scroll) →
   crear cuenta → cuéntanos cómo vendes → sube tus documentos → documentos listos, y la 2.ª laptop muestra «Enviamos tus documentos a revisión»
 · muesca superior en los teléfonos verticales; cierre con fundido a negro (118.75–120 s)
Uso:  python3 -I componer_pantallas_v8.py probe <corte.mp4> <ov_dir> <t1,t2,...> <salida.png>      (hoja de contacto, 960×540 por cuadro)
      python3 -I componer_pantallas_v8.py frame <corte.mp4> <ov_dir> <t1,t2,...> <carpeta_salida>  (cuadros a 1920×1080)
      python3 -I componer_pantallas_v8.py video <corte.mp4> <ov_dir> <salida.mp4>"""
import sys, os, json, time, subprocess, numpy as np, cv2
FF="/opt/homebrew/bin/ffmpeg"; W,H=1920,1080; FPS=24; K=1.5
D=os.path.dirname(os.path.abspath(__file__))
AS=os.path.abspath(os.path.join(D,'..','..','video-corto-40s','fuente','assets','pantallas'))+'/'
Q=json.load(open(os.path.join(D,'quads_cine_v2_v8c.json')))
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
def extend_fwd(T,last,n,nv=18,deg=2):
    """hacia delante con un ajuste cuadrático de los últimos nv cuadros (la tableta pequeña sale del cuadro por la izquierda mientras la cámara avanza)"""
    fr=np.arange(last-nv,last+1); P=np.stack([T[f].reshape(-1) for f in fr])
    co=[np.polyfit(fr,P[:,j],deg) for j in range(P.shape[1])]
    for f in range(last+1,last+n+1): T[f]=np.array([np.polyval(c,f) for c in co]).reshape(4,2)
extend_fwd(TABP,881,17)                   # 36.7 → 37.4 s: el ajuste por máscara termina en 881; la tableta sigue visible en el borde izquierdo
# v8b: «telefono» arranca en 1440 (60.0 s, armar_quads_v8b.py): la landing se ve desde que la cara se enciende de canto
extend_fwd(TAB,934,12,nv=10,deg=1)        # 38.9 → 39.4 s: la tableta de la izquierda sigue en cuadro mientras la cámara avanza; la imagen se queda hasta que sale
_J=json.load(open(os.path.join(D,'tel_mesa_v8d.json')))
for _f,_q in _J['quads'].items(): TELM[int(_f)]=np.array(_q)            # v8d: bordes visibles medidos (ya no se extrapola)
_DEFO={int(f):v for f,v in _J['desenfoque'].items()}
def defo_telm(f): return 0.0 if f<min(_DEFO) else _DEFO[min(f,max(_DEFO))]
# v8c: lap_b4 llega hasta 1443 (estabilizar_v8c.py sigue su borde derecho hasta que sale del cuadro)
def img(n):
    a=cv2.imread(AS+n,cv2.IMREAD_COLOR); return cv2.cvtColor(a,cv2.COLOR_BGR2RGB).astype(np.float32)/255.0
def img8(path):
    a=cv2.imread(path,cv2.IMREAD_COLOR); return cv2.cvtColor(a,cv2.COLOR_BGR2RGB)          # uint8: las capturas largas pesan mucho en float32
PF=os.path.abspath(os.path.join(D,'..','..','pantallas-sellers-alta-fidelidad'))+'/'
def f32(m): return m.astype(np.float32)*(1/255.0)
def mips(a,widths):
    return [cv2.resize(a,(w,int(round(a.shape[0]*w/a.shape[1]))),interpolation=cv2.INTER_AREA) for w in widths if w<a.shape[1]]+[a]
MOV_V=mips(img('movil_v.png'),(120,240,480,960))
# ── scroll del teléfono (v7): ventana que baja por la captura larga de la home móvil (movil_*_largo.png, ×3) ──
LONG_H=mips(img8(AS+'movil_h_largo.png')[:4300],(240,480,960,1600,2200)); LONG_V=mips(img8(AS+'movil_v_largo.png')[:4300],(120,240,480,960))
FULL_H=(2532,1170); FULL_V=(1170,2532)           # ancho y alto de la ventana visible en px de textura
def eo3(u):
    """gesto de scroll (v8c): arranca con velocidad 0 (el dedo ya toca la pantalla), acelera rápido y frena suave; antes 1-(1-u)^3 empezaba a 3× la velocidad media (tirón)"""
    u=min(1,max(0,u)); w=1-(1-u)**2; return w*w*(3-2*w)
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
        out.append(w_.astype(np.float32)*(1/255.0) if w_.dtype==np.uint8 else w_)
    return out
def _vel(fn,t,dt=0.02): return abs(fn(t+dt)-fn(t-dt))/(2*dt)/FPS      # px de textura por cuadro
SEG_H=[(62.0,63.1,1000),(63.7,64.6,900),(65.2,66.2,800)]               # teléfono en la mano → llena el cuadro (64.2–64.8) → flash 66.0
SEG_V=[(66.5,67.7,1100)]                                               # teléfono vertical sobre el mapa
SEG_C=[(81.4,82.6,600),(83.4,84.6,600)]                                # teléfono de C2 bajo el aro
yh=lambda t: scroll_y(t,SEG_H,30.0,62.0)
yv=lambda t: scroll_y(t,SEG_V,25.0,66.4)
yc=lambda t: scroll_y(t,SEG_C,20.0,81.0)
def aspect(q): return (np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))
# ── texturas de la v8 ──
LONG_D=mips(img8(AS+'home_d_ninja_navidad_v2.png'),(320,640,1280)); FULL_D=(2560,1484)         # home del Shop (escritorio, ×2) con el slide «Ninja»; ventana 1280×742 css = 1.72:1, la proporción de la pantalla de la laptop
LAND=mips(img8(AS+'landing_sellers_2x.png'),(320,640,1280))                           # landing de sellers (Figma «Sellers» · HiFi landing, 1280×4662 ×2)
SEG_D=[(41.65,42.85,1900),(43.00,44.00,1470)]                # suman 3370: la ventana termina con el banner «Navidad en Totalplay Shop» (Figma) a la vista; asoma a los 43 s
SEG_LAND=[(48.40,49.40,1700),(49.60,50.60,2200),(50.85,51.90,2500),(52.15,53.20,1440)]   # suman 7840 = 9324 − 1484: termina en la banda «Quiero vender»
yD=lambda t: scroll_y(t,SEG_D,12.0,44.0)
yLd=lambda t: scroll_y(t,SEG_LAND)
_STAT={}
def stat_(name):
    """pantallas fijas del registro de sellers (alta fidelidad, 2560×1664 → se recorta a la proporción de la laptop 2560×1484)"""
    if name not in _STAT:
        fn={'crear':'p1-1-crear-cuenta.png','vende':'p2-0-elige-que-vendes.png','docs':'p3-0-documentos-persona-fisica.png','listos':'p3-6-todos-listos.png','revision':'p3-7-enviados-a-revision.png'}[name]
        _STAT[name]=[f32(m) for m in mips(img8(PF+fn)[:1484],(320,640,1280))]
    return _STAT[name]
def crop_ar(mips_,ar):
    out=[]
    for m in mips_:
        h,w=m.shape[:2]; ch=int(round(w/ar))
        if ch<=h: out.append(np.ascontiguousarray(m[:ch]))
        else: cw=int(round(h*ar)); x0=(w-cw)//2; out.append(np.ascontiguousarray(m[:,x0:x0+cw]))
    return out
AR_TM=float(np.median([aspect(TELM[f]) for f in range(845,880)]))
TB_TEX=[f32(m) for m in mips(img8(AS+'tableta_cuadrada.png'),(320,640,1280))]       # vista de tableta del Shop, 1024×990 → 1.03:1
TP_TEX=[f32(m) for m in mips(img8(AS+'tableta_4x3.png'),(320,640,1280))]            # 1024×767 → 1.33:1
def ar_centro(q):
    """proporción aparente de la pantalla en su centro: largo del eje horizontal / largo del eje vertical (derivadas de la homografía del cuadrilátero)"""
    src=np.array([[0,0],[1,0],[1,1],[0,1]],np.float32); H_=cv2.getPerspectiveTransform(src,np.asarray(q,np.float32)).astype(float)
    def g(s_,v_): w_=H_@np.array([s_,v_,1.0]); return w_[:2]/w_[2]
    e=1e-3; gs=(g(.5+e,.5)-g(.5-e,.5))/(2*e); gv=(g(.5,.5+e)-g(.5,.5-e))/(2*e)
    return float(np.hypot(*gs)/np.hypot(*gv))
_kf=sorted(TELM); _lr=np.log([ar_centro(TELM[f]) for f in _kf])
_g=np.exp(-0.5*(np.arange(-9,10)/3.0)**2); _g/=_g.sum()                     # suavizado gaussiano de 3 cuadros sobre log ρ
_lrs=np.convolve(np.pad(_lr,9,mode='edge'),_g,mode='valid')
AR_TEL={f:float(np.exp(v)) for f,v in zip(_kf,_lrs)}
def ar_tel(f): return AR_TEL[min(max(f,_kf[0]),_kf[-1])]
# v8e: el teléfono de la mesa está reclinado y la cámara lo recorre, así que su proporción aparente cambia de ~0.9 a ~0.55; con un recorte fijo la interfaz se estiraba
# hasta 1.6× en vertical y se cizallaba. Ahora la ventana de la página (siempre desde arriba, de ancho completo) toma en cada cuadro la proporción aparente de la pantalla: sin estiramiento.
def pantalla_encendida(w,h):
    """v8f: pantalla de teléfono encendida sin interfaz: un solo degradado liso del morado oscuro del Shop al rojo, con un brillo suave; sin líneas, bloques ni texto que se vean torcidos"""
    y=np.linspace(0,1,h,dtype=np.float32)[:,None]; x=np.linspace(0,1,w,dtype=np.float32)[None,:]
    k=np.clip((y-0.04)/0.70,0,1); k=(k*k*(3-2*k))[...,None]
    c0=np.array([0.16,0.06,0.22],np.float32); c1=np.array([0.72,0.04,0.09],np.float32); c2=np.array([0.86,0.12,0.10],np.float32)
    img_=c0*(1-k)+c1*k
    k2=np.clip((y-0.70)/0.30,0,1); k2=(k2*k2*(3-2*k2))[...,None]; img_=img_*(1-k2)+c2*k2                      # abajo, un poco más cálido
    hl=np.exp(-(((x-0.40)/0.60)**2+((y-0.50)/0.34)**2)).astype(np.float32)[...,None]*0.12                      # brillo suave en el centro
    return np.clip(img_+hl*np.array([1.0,0.5,0.35],np.float32),0,1).astype(np.float32)
MOV_G=[pantalla_encendida(w_,int(round(w_/0.46))) for w_ in (120,240,480,960)]
def pantalla_apagada(w,h):
    """v8g: vidrio de un teléfono apagado: casi negro, con un reflejo tenue y cálido de las luces del salón (arriba) y una franja diagonal suave"""
    y=np.linspace(0,1,h,dtype=np.float32)[:,None]; x=np.linspace(0,1,w,dtype=np.float32)[None,:]
    base=np.array([0.030,0.028,0.034],np.float32)+np.array([0.070,0.048,0.040],np.float32)*np.exp(-((y-0.05)/0.45)**2)[...,None]
    d=(x*0.9+y*0.55)-0.62; streak=np.exp(-(d/0.10)**2).astype(np.float32)[...,None]*np.array([0.060,0.050,0.045],np.float32)
    return np.clip(base+streak,0,1).astype(np.float32)
import os as _os
TELM_MODE=_os.environ.get('TELM_MODE','oscuro')
MOV_O=[pantalla_apagada(w_,int(round(w_/0.46))) for w_ in (120,240,480,960)]
tex_telm=(lambda t: MOV_O) if TELM_MODE=='oscuro' else (lambda t: MOV_G)
SCHED_LAP=[(48.10,'landing',0.4),(53.30,'crear',0.4),(54.35,'vende',0.4),(55.35,'docs',0.4),(56.30,'listos',0.4)]    # (entra a las…, contenido, duración del cruce); antes de 47.35 s la laptop muestra la home
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def eio(u): u=min(1,max(0,u)); return 4*u*u*u if u<.5 else 1-(-2*u+2)**3/2     # cúbica, igual que eInOut del HTML
def src_of(name,t):
    if name=='home': return win(LONG_D,FULL_D,yD(t),0.30*_vel(yD,t))
    if name=='landing': return win(LAND,FULL_D,yLd(t),0.30*_vel(yLd,t))
    return stat_(name)
def tex_lap(t):
    cur='home'; out=None
    for ts,nm,xf in SCHED_LAP:
        u=ease((t-(ts-xf/2))/xf)
        if u>=0.999: cur=nm; out=None
        elif u>0:
            if out is None: out=src_of(cur,t)
            nxt=src_of(nm,t); out=[x*(1-u)+y*u for x,y in zip(out,nxt)]; break
    return out if out is not None else src_of(cur,t)

tex_ph=lambda t: win(LONG_H,FULL_H,yh(t),0.30*_vel(yh,t))
tex_ph5=lambda t: win(LONG_V,FULL_V,yv(t),0.30*_vel(yv,t))
tex_tb=lambda t: TB_TEX
tex_tabp=lambda t: TP_TEX
tex_lapb4=lambda t: stat_('revision')
tex_c2=lambda t: win(LONG_V,FULL_V,yc(t),0.30*_vel(yc,t))
fin=lambda t,a,d: ease((t-a)/d); fout=lambda t,a,d: 1-ease((t-a)/d)
# ── «entrar a la pantalla» ──
def rect(x0,y0,w,h): return np.array([[x0,y0],[x0+w,y0],[x0+w,y0+h],[x0,y0+h]],np.float32)
RECT_L=rect(240,40,1440,835)        # pantalla de la laptop 1.72:1; debajo queda el tercio inferior para el rótulo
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
FADE_OUT=(124.40,125.0)       # v8c: el video llega a negro en 125 s
N_FRAMES=3000; BG_IN=(119.1,1.25)   # fondo de cierre: desenfoque y oscurecimiento del último plano de 119.1 a 120.35 s
FLASH2=[(57.70,57.89,58.15,0.75)]    # (inicio, pico, fin, intensidad): cubre el cambio de laptop B3→B4 (disolvencia con doble imagen de 57.75 a 58.05 s)
def flash(out,t):
    for t0,p,d in FLASH:
        a=(p*(1-ease((t-(t0+0.25))/(d-0.25))) if t>=t0+0.25 else p) if t>=t0 else 0
        if a>0.003: out=255-(255-out)*(1-a*np.array([1.0,0.94,0.80],np.float32))
    return out
# ── capas ──
LAYERS=[
  dict(T=LAP,   tex=tex_lap,   a=lambda t: fin(t,34.62,0.30)*fout(t,57.84,0.10), rad=0.010, sc=1.004, gain=0.95, kind='lap'),
  dict(T=PHO,   tex=tex_ph,    a=lambda t: fin(t,59.96,0.05)*fout(t,P_END-0.02,0.02), rad=0.072, sc=1.018, gain=0.95, kind='pho', notch=True),
  dict(T=TAB,   tex=tex_tb,    a=lambda t: fin(t,34.62,0.30)*fout(t,39.15,0.20),  rad=0.030, sc=1.0,   gain=0.95),
  dict(T=PH5,   tex=tex_ph5,   a=lambda t: fin(t,66.4,0.12)*fout(t,68.1,0.2),    rad=0.075, sc=1.010, gain=0.95, vnotch=True),
  dict(T=TELM,  tex=tex_telm,  kind='home', a=lambda t: fin(t,34.62,0.30)*fout(t,39.14,0.10),  rad=0.075, sc=1.0,   gain=1.0, defo=defo_telm),
  dict(T=TABP,  tex=tex_tabp,  a=lambda t: fin(t,34.62,0.30)*fout(t,37.25,0.2),  rad=0.030, sc=1.0,   gain=0.95),
  dict(T=LAPB4, tex=tex_lapb4, a=lambda t: fin(t,57.84,0.10)*fout(t,59.83,0.09),  rad=0.012, sc=1.004, gain=0.95),
  dict(T=C2,    tex=tex_c2,    a=lambda t: fin(t,81.05,0.5)*fout(t,85.5,0.7),    rad=0.07,  sc=0.93,  gain=0.5,  mode='screen', vnotch=True),
]
_cache={}
def glass(h,w,rad,notch=False,vnotch=False):
    k=(h,w,rad,notch,vnotch)
    if k in _cache: return _cache[k]
    while len(_cache)>10: _cache.pop(next(iter(_cache)))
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
    if vnotch:                                  # isla/muesca superior del teléfono vertical: centrada, 26 % del ancho × 3 % del ancho de alto
        nw=int(0.26*w); nh=max(4,int(0.030*w)); x0=(w-nw)//2; y0=int(0.016*w); rr=nh//2
        cv2.rectangle(nm,(x0+rr,y0),(x0+nw-rr,y0+nh),1,-1); cv2.circle(nm,(x0+rr,y0+rr),rr,1,-1); cv2.circle(nm,(x0+nw-rr,y0+rr),rr,1,-1)
        nm=cv2.GaussianBlur(nm,(0,0),max(0.6,w*0.0006))
    _cache[k]=(vig[...,None],band[...,None],m,nm[...,None]); return _cache[k]
YN,XN=np.mgrid[0:H,0:W].astype(np.float32); YN/=H; XN/=W
_rng=np.random.default_rng(7); GRAIN=(_rng.normal(0,1,(6,H,W)).astype(np.float32)*0.011)
def rounded_mask(R,pad,rad):
    m=np.zeros((H,W),np.float32); x0,y0=int(R[0][0]-pad),int(R[0][1]-pad); x1,y1=int(R[2][0]+pad),int(R[2][1]+pad)
    cv2.rectangle(m,(x0+rad,y0),(x1-rad,y1),1,-1,cv2.LINE_AA); cv2.rectangle(m,(x0,y0+rad),(x1,y1-rad),1,-1,cv2.LINE_AA)
    for cx,cy in ((x0+rad,y0+rad),(x1-rad,y0+rad),(x0+rad,y1-rad),(x1-rad,y1-rad)): cv2.circle(m,(cx,cy),rad,1,-1,cv2.LINE_AA)
    return m
def mascara_pantalla(rgb,q,step=5,cap=34,dil=51):
    """máscara de la pantalla real del teléfono, medida por color: relleno por inundación desde el centro del cuadrilátero (rango flotante: sigue degradados suaves y para en el bisel; rango fijo: tope contra fugas),
    recortada al cuadrilátero dilatado 25 px. Devuelve (máscara uint8, fracción de la inundación que cayó fuera del cuadrilátero: >0.08 = fuga, no es fiable)"""
    x0,y0=np.maximum(q.min(0)-70,0).astype(int); x1,y1=np.minimum(q.max(0)+70,[W,H]).astype(int)
    if x1-x0<30 or y1-y0<30: return np.zeros((H,W),np.uint8),1.0
    roi=cv2.GaussianBlur(rgb[y0:y1,x0:x1],(0,0),1.2); c=q.mean(0)
    sx=int(min(max(c[0]-x0,2),roi.shape[1]-3)); sy=int(min(max(c[1]-y0,2),roi.shape[0]-3))
    fl=4|cv2.FLOODFILL_MASK_ONLY|(255<<8); a_=np.zeros((roi.shape[0]+2,roi.shape[1]+2),np.uint8); b_=a_.copy()
    cv2.floodFill(roi.copy(),a_,(sx,sy),0,(step,)*3,(step,)*3,fl)
    cv2.floodFill(roi.copy(),b_,(sx,sy),0,(cap,)*3,(cap,)*3,fl|cv2.FLOODFILL_FIXED_RANGE)
    m=((a_[1:-1,1:-1]>0)&(b_[1:-1,1:-1]>0)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n<=1: return np.zeros((H,W),np.uint8),1.0
    m=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)*255
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,cs,-1,255,-1)        # sin huecos (isla, reflejos)
    full=np.zeros((H,W),np.uint8); full[y0:y1,x0:x1]=m
    qm=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(qm,q.astype(np.int32),255); qm=cv2.dilate(qm,np.ones((dil,dil),np.uint8))
    tot=max(int((full>0).sum()),1); fuera=float(((full>0)&(qm==0)).sum())/tot
    return cv2.bitwise_and(full,qm),fuera
def esquinas_mascara_rectas(m,recorte=0.18,tol=10.0):
    """cuatro esquinas (TL,TR,BR,BL) de una máscara casi rectangular: extremos del casco convexo como arranque y una recta ajustada a cada lado con los puntos del contorno
    (sin el 18 % de cada extremo, donde están las esquinas redondeadas); las esquinas son la intersección de rectas contiguas"""
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)[:,0,:].astype(np.float32)
    hull=cv2.convexHull(c)[:,0,:]; s_=hull.sum(1); d_=hull[:,0]-hull[:,1]
    P=np.array([hull[np.argmin(s_)],hull[np.argmax(d_)],hull[np.argmax(s_)],hull[np.argmin(d_)]],np.float32)
    lines=[]
    for i in range(4):
        a_,b_=P[i],P[(i+1)%4]; v=b_-a_; L=float(np.hypot(*v)); 
        if L<4: return None
        u=v/L; nrm=np.array([-u[1],u[0]]); rel=c-a_; t_=rel@u/L; dist=np.abs(rel@nrm)
        sel=(t_>recorte)&(t_<1-recorte)&(dist<max(tol,0.12*L))
        if sel.sum()<6: return None
        vx,vy,x0,y0=cv2.fitLine(c[sel],cv2.DIST_L2,0,0.01,0.01).ravel(); lines.append((np.array([x0,y0]),np.array([vx,vy])))
    Q=[]
    for i in range(4):
        (p1,d1),(p2,d2)=lines[(i-1)%4],lines[i]; A=np.array([d1,-d2]).T
        if abs(np.linalg.det(A))<1e-3: return None
        k=np.linalg.solve(A,p2-p1); Q.append(p1+k[0]*d1)
    return np.array(Q,np.float32)
def esquinas_mascara(m,eps=0.03,fin=0.15):
    """cuatro esquinas (TL,TR,BR,BL) de la máscara de una pantalla: se aproxima el contorno por un polígono y se toman sus 4 aristas más largas (las que sobreviven a un
    pelo de bruma pegado a la máscara); una recta robusta (Huber) por arista, sin el 15 % de cada extremo, y las esquinas son la intersección de rectas contiguas"""
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if not cs: return None
    c=max(cs,key=cv2.contourArea); pts=c[:,0,:].astype(np.float32); per=cv2.arcLength(c,True); ap=cv2.approxPolyDP(c,eps*per,True)[:,0,:].astype(np.float32); n=len(ap)
    if n<4: return None
    idx=[int(np.argmin(((pts-v)**2).sum(1))) for v in ap]; edges=[]
    for i in range(n):
        a_,b_=idx[i],idx[(i+1)%n]; seg=pts[a_:b_+1] if b_>=a_ else np.vstack([pts[a_:],pts[:b_+1]])
        edges.append((float(np.hypot(*(ap[(i+1)%n]-ap[i]))),i,seg))
    top=sorted(sorted(edges,key=lambda e:-e[0])[:4],key=lambda e:e[1]); lines=[]
    for L_,i,seg in top:
        k=len(seg); lo,hi=int(k*fin),int(k*(1-fin)); sel=seg[lo:hi] if hi-lo>=4 else seg
        vx,vy,x0,y0=cv2.fitLine(sel,cv2.DIST_HUBER,0,0.01,0.01).ravel(); lines.append((np.array([x0,y0]),np.array([vx,vy])))
    Q=[]
    for j in range(4):
        (p1,d1),(p2,d2)=lines[j-1],lines[j]; A_=np.array([d1,-d2]).T
        if abs(np.linalg.det(A_))<1e-3: return None
        k=np.linalg.solve(A_,p2-p1); Q.append(p1+k[0]*d1)
    Q=np.array(Q,np.float32); cen=Q.mean(0); Q=Q[np.argsort(np.arctan2(Q[:,1]-cen[1],Q[:,0]-cen[0]))]; return np.roll(Q,-int(np.argmin(Q.sum(1))),0)
CORN={}; AR_H={}
_JI=os.path.join(D,'tel_mesa_v8j.json')
if os.path.exists(_JI):
    _JJ=json.load(open(_JI)); CORN={int(k):np.array(v,np.float32) for k,v in _JJ['q'].items()}; AR_H={int(k):float(v) for k,v in _JJ['ar'].items()}
def dibujar_home(out,base,f,a,sd):
    """v8i: home móvil del Shop sobre la pantalla real del teléfono de la mesa: homografía a las esquinas ajustadas, ventana con la proporción aparente de cada cuadro, recorte con la máscara medida por color"""
    if f not in CORN or a<=0.003: return out
    q=CORN[f]; sal=f>=934
    if f<840:                                          # bajo la bruma del destello la máscara por color falla: el recorte es el cuadrilátero seguido, con esquinas redondeadas
        m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.round(q).astype(np.int32),255); r_=max(2,int(0.045*min(np.hypot(*(q[1]-q[0])),np.hypot(*(q[3]-q[0])))))
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r_+1,2*r_+1))); fuera=0.0
    else:
        m,fuera=mascara_pantalla(base,q,dil=(9 if sal else 51))
    if (fuera>0.08 and not sal): return out
    ys,xs=np.nonzero(m)
    if len(xs)<50: return out
    tex=crop_ar(MOV_V,AR_H[f]); qw=float(0.5*(np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3]))))
    levels=sorted(tex,key=lambda t_:t_.shape[1]); ws=[t_.shape[1] for t_ in levels]; tw=qw*1.15
    if tw>=ws[-1]: parts=[(levels[-1],1.0)]
    elif tw<=ws[0]: parts=[(levels[0],1.0)]
    else:
        j=next(i for i,w_ in enumerate(ws) if w_>=tw); i=j-1; tt_=(np.log(tw)-np.log(ws[i]))/(np.log(ws[j])-np.log(ws[i])); parts=[(levels[i],1-tt_),(levels[j],tt_)]
    wt=0
    for tex_,wgt in parts:
        tex_=np.ascontiguousarray(tex_); h,w=tex_.shape[:2]
        M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],np.float32),q.astype(np.float32))
        wt=wt+wgt*cv2.warpPerspective(np.clip(tex_*0.94,0,1),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    wt=cv2.GaussianBlur(wt,(0,0),float(np.hypot(0.95,sd))); wt=np.clip(wt+GRAIN[f%6][...,None]*1.0,0,1)
    pad=int(4+3*sd); x0,y0=max(xs.min()-pad,0),max(ys.min()-pad,0); x1,y1=min(xs.max()+pad+1,W),min(ys.max()+pad+1,H)
    mc=cv2.dilate(m[y0:y1,x0:x1],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)),iterations=1+int(round(0.5*sd)))
    mf=cv2.GaussianBlur(mc.astype(np.float32)/255,(0,0),float(np.hypot(0.9,sd)))
    al=(mf*a)[...,None]; out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-al)+wt[y0:y1,x0:x1]*255*al
    return out
def vidrio_apagado(bw,bh):
    """vidrio de un teléfono apagado: casi negro, reflejo tenue y cálido arriba y una franja diagonal suave"""
    y=np.linspace(0,1,bh,dtype=np.float32)[:,None]; x=np.linspace(0,1,bw,dtype=np.float32)[None,:]
    base_=np.array([0.030,0.028,0.034],np.float32)+np.array([0.070,0.048,0.040],np.float32)*np.exp(-((y-0.05)/0.45)**2)[...,None]
    d=(x*0.9+y*0.55)-0.62; return np.clip(base_+np.exp(-(d/0.10)**2).astype(np.float32)[...,None]*np.array([0.060,0.050,0.045],np.float32),0,1)
def dibujar_vidrio(out,base,q,a,sd,f):
    sal=f>=934                                      # la pantalla sale por la derecha y por abajo: el recuadro medido (v8d) sí la sigue, así que se recorta a él (4 px) y se deja de vigilar la fuga
    m,fuera=mascara_pantalla(base,q,dil=(9 if sal else 51))
    if (fuera>0.08 and not sal) or a<=0.003: return out
    ys,xs=np.nonzero(m)
    if len(xs)<50: return out
    pad=int(4+3*sd); x0,y0=max(xs.min()-pad,0),max(ys.min()-pad,0); x1,y1=min(xs.max()+pad+1,W),min(ys.max()+pad+1,H)
    mc=m[y0:y1,x0:x1]
    mc=cv2.dilate(mc,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)),iterations=1+int(round(0.5*sd)))                  # cubre el borde claro del bisel
    mf=cv2.GaussianBlur(mc.astype(np.float32)/255,(0,0),float(np.hypot(0.9,sd)))
    bx0,by0,bx1,by1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    gl_=vidrio_apagado(bx1-bx0,by1-by0)                                                                                      # reflejo en coordenadas de la pantalla
    dk=np.zeros((y1-y0,x1-x0,3),np.float32)+gl_[0,0]; dk[by0-y0:by1-y0,bx0-x0:bx1-x0]=gl_
    dk=cv2.GaussianBlur(dk,(0,0),float(np.hypot(0.6,sd)))
    dk=np.clip(dk+GRAIN[f%6][y0:y1,x0:x1][...,None],0,1)
    al=(mf*a)[...,None]; out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-al)+dk*255*al
    return out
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
        if kind=='home':                                  # v8i: home móvil sobre la pantalla real del teléfono de la mesa
            out=dibujar_home(out,base,f,a,(L['defo'](f) if 'defo' in L else 0.0)); continue
        if kind=='mask':                                  # v8h: teléfono de la mesa = máscara de su pantalla real, oscurecida
            out=dibujar_vidrio(out,base,q,a,(L['defo'](f) if 'defo' in L else 0.0),f); continue
        tex=L['tex'](t); qw=float(0.5*(np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3]))))
        levels=sorted(tex,key=lambda m:m.shape[1]) if isinstance(tex,list) else [tex]
        if len(levels)==1: parts=[(levels[0],1.0)]
        else:                                    # mipmaps con mezcla trilineal: dos niveles contiguos alrededor de qw·1.15 (sin saltos de nitidez al crecer o encoger)
            ws=[m.shape[1] for m in levels]; tw=qw*1.15
            if tw>=ws[-1]: parts=[(levels[-1],1.0)]
            elif tw<=ws[0]: parts=[(levels[0],1.0)]
            else:
                j=next(i for i,w_ in enumerate(ws) if w_>=tw); i=j-1; tt_=(np.log(tw)-np.log(ws[i]))/(np.log(ws[j])-np.log(ws[i])); parts=[(levels[i],1-tt_),(levels[j],tt_)]
        wt=0; wm=0
        for tex_,wgt in parts:
            tex_=np.ascontiguousarray(tex_); h,w=tex_.shape[:2]
            vig,band,m,nm=glass(h,w,L['rad'],L.get('notch',False),L.get('vnotch',False)); tx=np.clip(tex_*vig*L['gain']+band,0,1)
            if L.get('notch') or L.get('vnotch'): tx=tx*(1-nm)+np.array([0.035,0.035,0.04],np.float32)*nm
            M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],np.float32),q)
            wt=wt+wgt*cv2.warpPerspective(tx,M,(W,H),flags=cv2.INTER_LINEAR)
            wm=wm+wgt*cv2.warpPerspective(m,M,(W,H),flags=cv2.INTER_LINEAR)
        sd=L['defo'](f) if 'defo' in L else 0.0                 # v8d: desenfoque de profundidad de campo (σ extra en px de 1080p)
        wm=cv2.GaussianBlur(wm,(0,0),float(np.hypot(0.8,sd)))
        wt=cv2.GaussianBlur(wt,(0,0),float(np.hypot(np.interp(qw,[400,560,1100,1500],[0.95,0.95,0.60,0.40]),sd)))     # nitidez continua según el tamaño en el cuadro
        wt=np.clip(wt+GRAIN[f%6][...,None]*float(np.interp(qw,[900,1300],[1.0,0.45])),0,1)                 # grano del clip
        al=(wm*a)[...,None]
        glow=cv2.GaussianBlur(wm*a,(0,0),30)[...,None]*tx.reshape(-1,3).mean(0)
        if mode=='screen':
            out=out*(1-al)+(255-(255-out)*(1-np.clip(wt,0,1)))*al
            continue
        out=out*(1-al)+wt*255*al
        out=out+(255-out)*L.get('gl',0.16)*glow*(1-al)
    out=flash(out,t)
    for a0,pk,a1,amp in FLASH2:
        if a0<t<a1:
            a=amp*(ease((t-a0)/(pk-a0)) if t<pk else 1-ease((t-pk)/(a1-pk))); out=255-(255-out)*(1-a*np.array([1.0,0.94,0.80],np.float32))
    eb=ease((t-BG_IN[0])/BG_IN[1])                            # cierre (v8c): el plano se desenfoca, se oscurece y queda un fondo rojo profundo con un respiro de luz; el logo y los destellos salen de cine_v2.html
    if eb>0.001:
        bl=cv2.GaussianBlur(out,(0,0),6+34*eb); out=out*(1-eb)+bl*eb
        out=out*(1-0.84*eb)
        r2=((XN-.5)**2*1.6+(YN-.5)**2)*2.4; br=0.8+0.2*np.sin(2*np.pi*max(0.0,t-119.1)/3.6)
        out=out+np.array([46,16,6],np.float32)*(np.exp(-r2*2.2)*eb*br)[...,None]
    ff=ease((t-FADE_OUT[0])/(FADE_OUT[1]-FADE_OUT[0]))        # fundido final a negro (124.4–125 s); el logo se apaga por su cuenta en cine_v2.html, un instante después
    if ff>0: out=out*(1-ff)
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
        f0=int(sys.argv[5]) if len(sys.argv)>6 else 0; f1=int(sys.argv[6]) if len(sys.argv)>6 else N_FRAMES      # opcional: solo los cuadros [f0, f1) (para rehacer un tramo o repartir el render entre procesos)
        while not os.path.exists(os.path.join(ov,"activos.json")): time.sleep(5)
        nb=min(f1,2880)-f0                                  # cuadros que vienen del corte base (el corte dura 120 s); los siguientes retienen su último plano
        dec=None
        if nb>0:
            ent=["-ss",f"{f0/FPS-0.004:.4f}"] if f0 else []
            dec=subprocess.Popen([FF,"-v","error"]+ent+["-i",corte,"-frames:v",str(nb),"-vf",f"scale={W}:{H}:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
        enc=subprocess.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",sal],stdin=subprocess.PIPE)
        sz=W*H*3; last=None
        for f in range(f0,f1):
            b=dec.stdout.read(sz) if (dec is not None and f<2880) else b''
            if len(b)==sz: last=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); a=last.copy()
            else:
                if last is None: last=grab(corte,2879/FPS)
                a=last.copy()
            a=draw_screens(a,f); a=overlay(a,ov,f)
            enc.stdin.write(np.ascontiguousarray(a).tobytes())
            if (f-f0)%120==0: print('cuadro',f,flush=True)
        enc.stdin.close(); enc.wait(); print('cuadros',f1-f0)
