#!/usr/bin/env bash
# Renderiza el montaje completo (56,8 s, 1080x1920, 30 fps) y lo codifica con la música.
# Uso: ./hacer_reel.sh            -> ../reel_tarifas_santa_rosa.mp4
set -euo pipefail
cd "$(dirname "$0")"
FR=cuadros_reel
rm -rf "$FR"; mkdir -p "$FR"
[ -d node_modules/playwright ] || { npm install --no-save playwright@1 >/dev/null && npx playwright install chromium; }
node render.js "$FR" 0 56.8 30 0/2 & node render.js "$FR" 0 56.8 30 1/2 & wait
ffmpeg -v error -y -framerate 30 -i "$FR/f%05d.jpg" -i music.wav -i crowd.wav \
  -filter_complex "[1:a][2:a]amix=inputs=2:weights=1 0.5:normalize=0,alimiter=limit=0.89[a]" \
  -map 0:v -map "[a]" -t 56.8 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart ../reel_tarifas_santa_rosa.mp4
echo "Listo: $(cd .. && pwd)/reel_tarifas_santa_rosa.mp4"
