#!/usr/bin/env bash
# Convierte los PNG de Blender (render_cine/<toma>/f0001.png ...) en cuadros JPEG a 30 fps para el montaje.
# Uso: ./preparar_clips.sh            (procesa las tomas que existan: hero, crowd, noticia)
set -euo pipefail
cd "$(dirname "$0")"
dur(){ case "$1" in hero) echo 4.4;; *) echo 4.2;; esac; }   # compatible con el bash 3 de macOS
echo "window.CLIPS = {" > clips.js.tmp
for shot in hero crowd noticia; do
  src="render_cine/$shot"
  [ -f "$src/f0001.png" ] || { echo "· $shot: sin render, se usa la versión anterior"; continue; }
  if [ "$shot" = hero ]; then dst="hero"; else dst="clips/$shot"; fi
  mkdir -p "$dst"; rm -f "$dst"/f*.jpg
  # 24 fps de Blender -> 30 fps del reel con interpolación de movimiento
  ffmpeg -v error -y -framerate 24 -i "$src/f%04d.png" \
    -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4" \
    -q:v 2 "$dst/f%04d.jpg"
  n=$(ls "$dst"/f*.jpg | wc -l | tr -d ' ')
  need=$(awk -v d="$(dur $shot)" 'BEGIN{printf "%d", d*30+0.5}')
  last=$(ls "$dst"/f*.jpg | tail -1)
  while [ "$n" -lt "$need" ]; do n=$((n+1)); cp "$last" "$dst/f$(printf %04d $n).jpg"; done
  echo "  $shot: { n: $n }," >> clips.js.tmp
  echo "· $shot: $n cuadros listos en $dst/"
done
echo "};" >> clips.js.tmp
mv clips.js.tmp clips.js
echo "clips.js actualizado"
