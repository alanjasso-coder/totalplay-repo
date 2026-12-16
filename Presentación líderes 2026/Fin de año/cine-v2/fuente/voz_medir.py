"""Cine v2 · mide las tomas de voz: duración hablada (sin el silencio de los extremos), nivel RMS hablado y pico.
Uso: voz_medir.py <carpeta> [<carpeta2> ...]  → tabla en pantalla"""
import sys, os, glob, wave, subprocess, numpy as np
FF='/opt/homebrew/bin/ffmpeg'
def leer(p):
    r=subprocess.run([FF,'-v','error','-i',p,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
def recorte(x,sr=48000,umbral_db=-45,hold=0.03):
    """índices [a,b) del tramo hablado: primer y último punto cuya envolvente (ventanas de 10 ms) supera el umbral"""
    n=sr//100; e=np.sqrt(np.convolve(x[:len(x)//n*n]**2,np.ones(1))[:len(x)//n*n].reshape(-1,n).mean(1)+1e-12)
    db=20*np.log10(e); pico=db.max(); idx=np.where(db>max(umbral_db,pico-38))[0]
    if len(idx)==0: return 0,len(x)
    return max(0,(idx[0])*n-int(hold*sr)),min(len(x),(idx[-1]+1)*n+int(hold*sr))
def f0_mediana(x,sr=48000):
    """tono medio (Hz) por autocorrelación en tramos con voz (marco 40 ms, paso 10 ms, 70–400 Hz): solo para comparar tomas entre sí"""
    d=4; y=x[::d]; sr2=sr//d; n=int(0.04*sr2); h=int(0.01*sr2); lo,hi=int(sr2/400),int(sr2/70); out=[]
    for i in range(0,len(y)-n,h):
        m=y[i:i+n]; m=m-m.mean()
        if np.sqrt(np.mean(m**2))<0.01: continue
        a=np.correlate(m,m,'full')[n-1:]; a=a/(a[0]+1e-12); k=lo+np.argmax(a[lo:hi])
        if a[k]>0.55: out.append(sr2/k)
    return float(np.median(out)) if len(out)>8 else float('nan')
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
if __name__=="__main__":
    print(f"{'archivo':34s} {'dur_total':>9s} {'hablada':>8s} {'RMS_dBFS':>9s} {'pico':>7s} {'f0_Hz':>6s}")
    for d in sys.argv[1:]:
        for p in sorted(glob.glob(os.path.join(d,'*.wav'))):
            x=leer(p); a,b=recorte(x); h=x[a:b]
            print(f"{os.path.basename(p):34s} {len(x)/48000:9.2f} {(b-a)/48000:8.2f} {rms_db(h):9.1f} {20*np.log10(np.abs(h).max()+1e-12):7.1f} {f0_mediana(h):6.0f}")
