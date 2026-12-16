"""Edita las pistas de Lyria (The_December_Peak, Midwinter_Gala; 120 BPM exactos) a 60 s sobre el mapa del animático.
Pista A (hasta el corte X) = pista(t − 0.97): el golpe de entrada cae en 9.0 s. Pista B (desde X) = pista(t + 8.03): el golpe final cae en 54.0 s.
Esperaba archivos f32le estéreo a 48 kHz en mus/ (se generan con ffmpeg -ar 48000 -ac 2 -f f32le). Se usó desde el directorio de trabajo del scratchpad.
"""
import numpy as np, sys, wave
SR=48000
def load(n): return np.fromfile(f"mus/{n}.f32",dtype=np.float32).reshape(-1,2)
def chroma(m,a,b):
    seg=m[int(a*SR):int(b*SR)]
    if len(seg)<4096: return np.zeros(12)
    N=8192; ch=np.zeros(12)
    for i in range(0,max(1,len(seg)-N),N//2):
        w=seg[i:i+N]
        if len(w)<N: break
        s=np.abs(np.fft.rfft(w*np.hanning(N)))**2; fr=np.fft.rfftfreq(N,1/SR)
        ok=(fr>60)&(fr<2000); pc=(np.round(12*np.log2(fr[ok]/261.63))%12).astype(int)
        np.add.at(ch,pc,s[ok])
    return ch/(np.linalg.norm(ch)+1e-9)
def rmsdb(m,a,b):
    s=m[int(a*SR):int(b*SR)]; return 20*np.log10(np.sqrt(np.mean(s**2))+1e-9)
def build(n,drop,offA,offB,X,xf=0.3,out_len=60.0):
    x=load(n); out=np.zeros((int(out_len*SR),2),np.float32)
    def take(t0,t1,off):  # tiempos de salida [t0,t1) con track = out + off
        a=int(round((t0+off)*SR)); b=int(round((t1+off)*SR)); seg=np.zeros((b-a,2),np.float32)
        lo=max(a,0); hi=min(b,len(x))
        if hi>lo: seg[lo-a:hi-a]=x[lo:hi]
        return seg
    i0=int(round(0*SR)); 
    A=take(0,out_len,offA); B=take(0,out_len,offB)
    t=np.arange(len(out))/SR
    # curva de mezcla: 1 = A, 0 = B, equipotencia alrededor de X
    u=np.clip((t-(X-xf/2))/xf,0,1); gA=np.cos(u*np.pi/2); gB=np.sin(u*np.pi/2)
    out=A*gA[:,None]+B*gB[:,None]
    return out.astype(np.float32)
def lufs_norm(y,target=-14.0):
    # medición simple con ffmpeg: guardar y devolver ganancia
    import subprocess
    y.tofile("mus/_tmp.f32")
    r=subprocess.run(["/opt/homebrew/bin/ffmpeg","-hide_banner","-nostats","-f","f32le","-ar","48000","-ac","2","-i","mus/_tmp.f32","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    I=[float(l.split()[1]) for l in r.splitlines() if l.strip().startswith("I:")][-1]
    return I
def write_wav(p,y):
    w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()

for n,drop,offA,offB,Xs in [("The_December_Peak",8.03,-0.97,8.03,[40.0,41.0,42.0,43.0,44.0,45.0]),("Midwinter_Gala",8.04,-0.96,8.04,[42.0])]:
    x=load(n); m=x.mean(1)
    print("==",n)
    best=None
    for X in Xs:
        a=X+offA; b=X+offB
        sc=(float(chroma(m,a-1,a)@chroma(m,b-1,b))+float(chroma(m,a,a+1)@chroma(m,b,b+1)))/2 - abs(rmsdb(m,a-1,a)-rmsdb(m,b,b+1))/20
        print(f"  corte en salida {X:5.1f}: pista A {a:5.2f} → pista B {b:5.2f}  similitud {sc:.3f}   (A {rmsdb(m,a-1,a):.1f} dB | B {rmsdb(m,b,b+1):.1f} dB)")
        if best is None or sc>best[0]: best=(sc,X)
    X=best[1] if n=="The_December_Peak" else Xs[0]
    y=build(n,drop,offA,offB,X)
    I=lufs_norm(y); g=10**((-14-I)/20); y=y*g
    pk=20*np.log10(np.abs(y).max()); print(f"  elegido X={X}; LUFS {I:.1f} → -14; pico {pk:.1f} dBFS")
    if pk>-1.5: y=y*10**((-1.5-pk)/20); print("  ajuste de pico a -1.5")
    write_wav(f"mus/{n}_60s.wav",y)
    db=[20*np.log10(np.sqrt(np.mean(y[int(k*SR):int((k+1)*SR)].mean(1)**2))+1e-9) for k in range(60)]
    print("  dB por segundo:"," ".join(f"{d:.0f}" for d in db))
