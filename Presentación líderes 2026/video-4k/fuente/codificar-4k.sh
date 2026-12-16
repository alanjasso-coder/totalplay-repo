#!/bin/zsh
# Codifica los fotogramas 4K (PNG) en los tres archivos de entrega. Uso: zsh codificar-4k.sh <carpeta de fotogramas>
# Un grano muy fino (noise) rompe las bandas en los fondos oscuros; no se ve a simple vista.
set -e
FR="$1"; A="audio/mezcla-v10.wav"; O=".."
# 1) Principal: H.264 4K UHD, el más compatible (PowerPoint, Windows, Mac, reproductores de eventos)
ffmpeg -v error -y -framerate 30 -i "$FR/f%04d.png" -i "$A" -vf "noise=alls=2:allf=t,format=yuv420p" \
  -c:v libx264 -preset slow -crf 14 -profile:v high -level:v 5.1 -maxrate 60M -bufsize 120M -x264-params aq-mode=3 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -tag:v avc1 \
  -c:a aac -b:a 320k -ar 48000 -af apad -shortest -movflags +faststart "$O/Totalplay-Shop-video-4K-UHD.mp4"
# 2) Máxima calidad: HEVC 10 bits 4K (menos bandas; Mac y Windows con la extensión HEVC)
ffmpeg -v error -y -framerate 30 -i "$FR/f%04d.png" -i "$A" -vf "noise=alls=1:allf=t,format=yuv420p10le" \
  -c:v libx265 -preset medium -crf 16 -x265-params aq-mode=3:log-level=error -tag:v hvc1 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 320k -ar 48000 -af apad -shortest -movflags +faststart "$O/Totalplay-Shop-video-4K-HEVC-10bit.mp4"
# 3) Respaldo: 1080p de alta calidad, para computadoras que no muevan bien el 4K
ffmpeg -v error -y -framerate 30 -i "$FR/f%04d.png" -i "$A" -vf "scale=1920:1080:flags=lanczos,noise=alls=2:allf=t,format=yuv420p" \
  -c:v libx264 -preset slow -crf 15 -profile:v high -level:v 4.2 -maxrate 25M -bufsize 50M -tag:v avc1 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 320k -ar 48000 -af apad -shortest -movflags +faststart "$O/Totalplay-Shop-video-1080p.mp4"
