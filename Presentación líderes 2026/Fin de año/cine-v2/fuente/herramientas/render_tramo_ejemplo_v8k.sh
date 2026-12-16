#!/bin/sh
cd "/Users/alanjasso/Totalplay Repo/Presentación líderes 2026/Fin de año/cine-v2/fuente"
S=/private/tmp/claude-501/-Users-alanjasso-Totalplay-Repo/24e8352d-cc03-4698-a406-a286a7e5e7b0/scratchpad; export S
printf '%s\n' "2250 2322 a" "2322 2394 b" "2394 2466 c" "2466 2538 d" "2538 2610 e" "2610 2680 f" "2680 2750 g" | xargs -P 7 -L 1 sh -c '$S/venv-logos/bin/python -I componer_pantallas_v8j.py video ../corte-base/cine_v2_corte_base_720p.mp4 ../graficos/v8k/ov $S/chunks_k/k_$2.mp4 $0 $1 > $S/chunks_k/k_$2.log 2>&1'
echo FIN > $S/chunks_k/FIN
