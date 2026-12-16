# MOTION.md · Reel "Ya tenemos las tarifas oficiales" · Gilberto Santa Rosa · Estadio Universitario

Referencia: reel Rawayana · Estadio Monumental (720×1280, 30 fps, 56,8 s). Medido con ffmpeg (cortes con umbral 0,2) y rejilla a 1 fps.

## Paleta (medida a ojo sobre la rejilla, hex aproximado)
- Fondo: negro #050505 con haces dorados (#E8C15A → transparente) radiales desde arriba.
- Acento: amarillo #F2C200 (chips, precios, palabras clave).
- Texto principal: blanco #FFFFFF, mayúsculas, itálica, condensado pesado (Inter Tight 800 italic / Anton).
- Tarjeta de zona: negro 85 % con borde 1 px #F2C200, título "ASÍ SE VERÍA DESDE AQUÍ" en amarillo 20 px.
- Subtítulo de voz: blanco 44 px, palabra clave en amarillo, abajo al 78 % de alto.

## Tabla de tomas de la referencia (s)
| Inicio | Fin | Toma |
|---|---|---|
| 0,0 | 4,4 | Aérea del estadio vacío → título "YA TENEMOS LAS TARIFAS OFICIALES", marca · estadio, chip "MEJOR PRECIO-VALOR" |
| 4,4 | 8,6 | Público de frente a la tarima, "LA GRAN NOTICIA → AL FINAL", "¿CON QUIÉN VAS? → MÁNDASELO" |
| 8,6 | 11,3 | Tarjeta mapa de zonas "ZONAS Y PRECIOS OFICIALES" |
| 11,3 | 13,1 | "5 ZONAS · 5 VISTAS" sobre tarima |
| 13,1 | 18,9 | /01 zona más cara: palabra grande + precio, tarjeta de distancia y tamaño aparente |
| 18,9 | 23,7 | /02 |
| 23,7 | 27,9 | /03 |
| 27,9 | 32,8 | /04 |
| 32,8 | 37,1 | /05 "LA GANADORA" |
| 37,1 | 43,7 | Comparación: chip cara vs chip ganadora, "≈X M MÁS CERCA EN PROMEDIO · $Y MENOS" |
| 43,7 | 47,3 | "CONSEJO · LLEGA TEMPRANO · la 1ª fila es de quien llegue primero" |
| 47,3 | 51,5 | "LA GRAN NOTICIA" |
| 51,5 | 53,8 | "¿CON QUIÉN VAS? MÁNDASELO" |
| 53,8 | 55,0 | "DISPONIBLE PARA TU MARCA" |
| 55,0 | 56,8 | Tarjeta de logo |

## Nuestra versión (1080×1920, 30 fps, 56,8 s)
Mismos tramos y mismos cortes de música. Siete zonas en lugar de cinco, 3,4 s cada una (13,1 → 36,9), de la más cara a la ganadora: /01 Box Premium 535 · /02 VIP Box 400 · /03 Palco 242 · /04 Campo Front 160 · /05 Zona 2 68 · /06 Zona 3 45 · /07 Campo Back 30 (E1) · 55 (E2) = LA GANADORA. Comparación 36,9–43,7: Palco $242 ≈105 m frente a Campo Back E1 $30 ≈76 m → ≈29 m más cerca y $212 menos.

Plano héroe propio (0–4,4 s): el Universitario de día y vacío se transforma en el concierto de noche (la tarima, el FOH y el público suben desde el suelo, el cielo pasa a noche, se encienden torres, haces y pantallas) mientras la cámara baja del aire al público. Render Blender 720×1280, 72 cuadros a 24 fps, retimado a 30 fps con interpolación de movimiento y escalado a 1080×1920.

Capa de inmersión en el compositor: haces de luz que barren desde la tarima (mezcla screen), luces de celulares que parpadean sobre el público, deriva de cámara en mano, flash en cada corte, confeti en la gran noticia, viñeta y grano. Fondos con gradación (contraste 1,42 · saturación 1,3) y cielo oscurecido.

Nota técnica: en esta escena el volumen de mundo (Principled Volume en el World) deja negro cualquier render aéreo con densidad > 0; la niebla del plano héroe va en una caja de 300×300×120 m con material de volumen.

## Fuentes de datos (nunca inventadas)
- Precios: 2001online (referencia en $): Campo Back E1 30 · Zona 3 45 · Campo Back E2 55 · Zona 2 68 · Campo Front 160 · Palco 242 · VIP Box 400 · Box Premium 535.
- Distancias: medidas en la escena 3D (origen home plate, tarima en y 92–108). Tamaño aparente: 170 cm × 0,6 / distancia.
- Fecha: sábado 18 de septiembre de 2027, Cusica, gira La Media Vuelta.
- Pendiente de Manuel: "la gran noticia" real y la marca que firma (hoy: placeholders marcados).

## Sonido
Pista original sintetizada (numpy/scipy): salsa a 96 BPM en Do menor, clave 2-3, congas, timbal, bajo tumbao y montuno de piano; golpe en cada cambio de zona, whoosh en los cortes, riser antes de la gran noticia. Debajo, ambiente de público sintetizado (`crowd.py`, ruido rosa filtrado con oleadas en 0 · 13,1 · 36,9 · 47,3 · 51,5 s) a −27 dBFS. Mezcla con limitador a −1 dBFS. Sin voz: el guion de locución va en `../guion_tarifas_zonas.md` con los números en palabras para ElevenLabs; los subtítulos del reel siguen ese guion.

## Fidelidad
- v1 (16 dic 2026): reel completo 56,8 s renderizado. Revisión de fidelidad con subagente pendiente: Manuel pidió evaluar primero la pasada de IA de Higgsfield (ver ../plan_higgsfield.md).
