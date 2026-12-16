# Proyecto · Estadio Universitario UCV · Gilberto Santa Rosa (18 sep 2027)

Reconstrucción 3D a escala real del Estadio Universitario de Caracas y reel vertical de tarifas por zona.
Dueño: Manuel. Trabaja en una Mac M5 Pro con Blender, VS Code y Claude Code. Responder siempre en español.

## Archivos clave
- `blend/estadio_ucv_santa_rosa_rev28.blend` · escena actual (Blender 5.2 o más nuevo). Origen en home plate, +Y hacia el jardín central, metros.
- `reel/motor/MOTION.md` · tabla de tomas, paleta, tipografía, datos y fidelidad. Leerlo antes de tocar el reel.
- `reel/motor/index.html` · montaje (textos, precios, mapa, efectos). `window.seek(t)` dibuja el segundo t.
- `reel/motor/blender/cine_local.py` · tomas cinematográficas 1080x1920 (hero, crowd, noticia).
- `reel/motor/preparar_clips.sh` · pasa los PNG de Blender a cuadros de 30 fps para el montaje.
- `reel/motor/hacer_reel.sh` · renderiza el montaje y codifica `reel/reel_tarifas_santa_rosa.mp4`.
- `reel/guion_tarifas_zonas.md` · guion y locución con números en letras.
- `reel/plan_higgsfield.md` · costos de la pasada opcional con IA (Higgsfield y MuAPI).

## Flujo completo en la Mac
```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender
cd ucv-concierto-santa-rosa/reel/motor/blender
$BL -b ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot hero
$BL -b ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot crowd
$BL -b ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot noticia
cd .. && ./preparar_clips.sh && ./hacer_reel.sh
```
Antes de un render completo, probar 2 o 3 cuadros con `--desde N --hasta N` y mostrarlos a Manuel.
Para revisar una toma en la ventana de Blender: el mismo comando sin `-b` y con `--ver`.

## Reglas
- Nunca inventar precios, fechas ni distancias. Precios de 2001online; distancias medidas en la escena.
- Pendientes de Manuel: texto real de "la gran noticia", logo de la marca, qué son E1 y E2 en Campo Back.
- No guardar el .blend después de correr `cine_local.py` (crea luces y niebla temporales).
- No usar la canción del reel de referencia. La música es `music.py` (sintetizada, propia).
- Entrega: MP4 1080x1920, 30 fps, H.264 CRF 16, AAC 192k, +faststart, 56,8 s.
- Antes de gastar créditos de IA (Higgsfield o MuAPI) decir el costo y esperar el sí de Manuel.
