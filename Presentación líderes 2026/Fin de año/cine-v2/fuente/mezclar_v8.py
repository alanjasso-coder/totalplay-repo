"""Mezcla final del cine v2 · v8b: música + voces + efectos (eventos retemporizados a los textos de la v8; ver efectos_cine_v2.py).
Uso: python3 mezclar_v8.py A|B   → mezcla/cine_v2_mezcla_completo_v8b_<A|B>.wav (+ efectos solos y tabla en efectos/)"""
import sys, os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import efectos_cine_v2 as E
R=os.path.abspath(os.path.join(D,'..'))+'/'
v=sys.argv[1]
E.mezclar(R+'musica/MUS_CV2_%s_120s.wav'%v, R+'voces/cine_v2_voces_stem.wav', R+'voces/cine_v2_voces_tabla.json',
          R+'mezcla/cine_v2_mezcla_completo_v8b_%s.wav'%v, solos=R+'efectos/cine_v2_efectos_v8b_%s.wav'%v)
E.tabla_json(R+'efectos/cine_v2_efectos_tabla_v8b.json')
