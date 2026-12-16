# Motor del reel "Ya tenemos las tarifas oficiales" · Gilberto Santa Rosa · Estadio Universitario

Todo se produce a costo $0: Blender (3D Jutsu de Higgsfield, ruta gratuita) para las vistas y el plano héroe, y un compositor HTML renderizado con Chromium (Playwright) para la tipografía, los haces de luz, las luces de celulares y el confeti. La música y el ambiente de público están sintetizados en Python (sin muestras de terceros).

## Archivos
- `index.html` · compositor. `window.seek(t)` pone la página en el segundo `t`. Los datos (zonas, precios, distancias, textos) están arriba del script, en `ZONES` y en los bloques `u0…u10`.
- `render.js` · renderiza cuadros 1080×1920 (JPEG q94) con Chromium sin interfaz.
- `music.py` → `music.wav` · salsa original a 96 BPM (Do menor), golpes en cada corte.
- `crowd.py` → `crowd.wav` · ambiente de público sintetizado con oleadas en los cortes.
- `hero/` · cuadros del plano héroe (día vacío → noche de concierto), `hero.mp4` de origen.
- `../renders/noche_pov_*.png` · las siete vistas nocturnas (revisión 28 de la escena 3D).
- `MOTION.md` · tabla de tomas, paleta, tipografía y fidelidad frente a la referencia.

## Comandos
Cuadros sueltos de prueba (lista de segundos, mínimo 2 valores):
```bash
node render.js /tmp/prueba 0 0 "1.2,15.5,40.8"
```
Render completo en dos procesos (4 CPU) y luego codificación:
```bash
node render.js /tmp/frames 0 56.8 30 0/2 & node render.js /tmp/frames 0 56.8 30 1/2 & wait
```
```bash
ffmpeg -y -framerate 30 -i /tmp/frames/f%05d.jpg -i music.wav -i crowd.wav \
  -filter_complex "[1:a][2:a]amix=inputs=2:weights=1 0.5:normalize=0,alimiter=limit=0.89[a]" \
  -map 0:v -map "[a]" -t 56.8 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ../reel_tarifas_santa_rosa.mp4
```
Cuadros del plano héroe (4,4 s a 30 fps) a partir del mp4 de Blender (72 cuadros a 24 fps):
```bash
ffmpeg -y -i hero/hero.mp4 -vf "setpts=1.4667*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6" -q:v 2 hero/f%04d.jpg
```

## Pendientes de Manuel
- Texto real de "la gran noticia" (bloque 47,3–51,5 s; hoy marcado como texto por confirmar).
- Logo y nombre de la marca que firma (bloque final; hoy "TU LOGO AQUÍ").
- Confirmar qué son E1 / E2 en Campo Back (se muestran tal cual: E1 $30 · E2 $55).
- Locución (ElevenLabs, voz Daniel): el guion con los números en letras está en `../guion_tarifas_zonas.md`; los subtítulos del reel ya siguen ese texto.
