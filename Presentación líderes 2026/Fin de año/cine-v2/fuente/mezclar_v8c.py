"""Mezcla final del cine v2 · v8c (125 s): música + voces + efectos, con el cierre largo.
La música A termina en 118 s (cae a −42 dB hacia 119.5 s) y no hay voces después de 117 s; se rellenan 5 s de silencio y los efectos de cierre
(tintineo, subida de luz, último destello y campana del logo; ver efectos_cine_v2.py) cubren de 119 a 125 s, con un fundido de salida de 123.9 a 125 s.
Uso: python3 mezclar_v8c.py A   → mezcla/cine_v2_mezcla_completo_v8c_<A>.wav (+ efectos solos y tabla en efectos/)"""
import sys, os, subprocess
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import musica_cine_v2 as MC
import efectos_cine_v2 as E
R=os.path.abspath(os.path.join(D,'..'))+'/'
v=sys.argv[1]; NEW=125.0; N=int(NEW*MC.SR)
def pad(src,dst):
    y=MC.cargar(src); y=np.concatenate([y,np.zeros((max(0,N-len(y)),2),np.float32)])[:N]; MC.escribir(dst,y)
os.makedirs(R+'mezcla/tmp_v8c',exist_ok=True)
pad(R+'musica/MUS_CV2_%s_120s.wav'%v, R+'mezcla/tmp_v8c/musica_%s_125s.wav'%v)
pad(R+'voces/cine_v2_voces_stem.wav', R+'mezcla/tmp_v8c/voces_125s.wav')
MC.DUR=NEW
out=R+'mezcla/cine_v2_mezcla_completo_v8c_%s.wav'%v
E.mezclar(R+'mezcla/tmp_v8c/musica_%s_125s.wav'%v, R+'mezcla/tmp_v8c/voces_125s.wav', R+'voces/cine_v2_voces_tabla.json', out+'.sin_fundido.wav',
          solos=R+'efectos/cine_v2_efectos_v8c_%s.wav'%v)
E.tabla_json(R+'efectos/cine_v2_efectos_tabla_v8c.json')
# fundido de salida: coseno de 123.9 a 125 s (la campana final se disuelve; ningún corte seco)
y=MC.cargar(out+'.sin_fundido.wav'); a=int(123.9*MC.SR); n=len(y)-a
g=np.ones(len(y),np.float32); g[a:]=0.5*(1+np.cos(np.pi*np.linspace(0,1,n)))
MC.escribir(out,y*g[:,None]); os.remove(out+'.sin_fundido.wav')
print('mezcla v8c:',out,'%.1f LUFS'%MC.lufs(y*g[:,None]),'pico %.1f dBFS'%(20*np.log10(np.abs(y*g[:,None]).max())),'duración %.2f s'%(len(y)/MC.SR))
