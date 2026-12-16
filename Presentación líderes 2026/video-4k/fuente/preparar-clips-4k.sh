#!/bin/zsh
# Extrae los clips de IA y los fondos en 4K (3840×2160) con los mismos cortes, velocidades y color del video principal.
# Los originales de Flow son 1080p: se escalan con Lanczos y un enfoque suave (no es 4K nativo).
# Uso: desde la carpeta video-4k/fuente →  zsh preparar-clips-4k.sh
set -e
C="../../video-principal/clips-ia"; R="../../reel-prueba/clips-ia"
UP="scale=3840:2160:flags=lanczos+accurate_rnd+full_chroma_int"
SH="unsharp=5:5:0.35:5:5:0"
MI="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
F="colorchannelmixer=rr=1:gg=0.42:gb=0.08:br=0.4:bb=0.6,curves=all='0/0 0.3/0.07 0.65/0.5 1/1',eq=saturation=1.25"
ffmpeg -v error -y -ss 0.3 -t 4.0 -i "$C/m1-auto.mp4" -vf "setpts=PTS*1.3,$MI,eq=contrast=1.04:saturation=1.04,$UP,$SH" -q:v 2 assets/m1e/f%04d.jpg &
ffmpeg -v error -y -ss 2.8 -t 5.05 -i "$C/m2-familia.mp4" -vf "setpts=PTS*1.92,$MI,eq=brightness=-0.035:contrast=1.06:saturation=1.03,colorbalance=bs=0.05:bm=0.02:rh=0.01,vignette=PI/5,$UP,$SH" -q:v 2 assets/m2e/f%04d.jpg &
ffmpeg -v error -y -ss 0.8 -i "$R/01-intro-a.mp4" -t 6 -vf "fps=30,$F,$UP" -q:v 2 assets/bg-intro/f%04d.jpg &
ffmpeg -v error -y -i "$R/00-ambiente-a.mp4" -vf "fps=30,$F,$UP" -q:v 2 assets/bg-amb/f%04d.jpg &
ffmpeg -v error -y -ss 2.4 -i "$R/06-cierre-a.mp4" -t 3.5 -vf "fps=30,$F,$UP" -q:v 2 assets/bg-end/f%04d.jpg &
wait
for s in m1e m2e bg-intro bg-amb bg-end; do echo "$s: $(ls assets/$s | wc -l | tr -d ' ') fotogramas"; done
