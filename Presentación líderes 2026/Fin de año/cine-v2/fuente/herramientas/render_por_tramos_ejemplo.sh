#!/bin/sh
cd "/Users/alanjasso/Totalplay Repo/Presentación líderes 2026/Fin de año/cine-v2/fuente"
S=/private/tmp/claude-501/-Users-alanjasso-Totalplay-Repo/24e8352d-cc03-4698-a406-a286a7e5e7b0/scratchpad; export S
seq 0 11 | xargs -P 5 -I{} sh -c 'n=$(printf %02d {}); f0=$((250*{})); f1=$((f0+250)); $S/venv-logos/bin/python -I componer_pantallas_v8c.py video ../corte-base/cine_v2_corte_base_720p.mp4 ../graficos/v8c/ov $S/chunks/c$n.mp4 $f0 $f1 > $S/chunks/c$n.log 2>&1'
echo FIN > $S/chunks/FIN
