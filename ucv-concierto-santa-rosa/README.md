# Estadio Universitario UCV — Concierto Gilberto Santa Rosa (18 sep 2027)

Reconstrucción 3D a escala real (metros) hecha en Blender 5.2 alojado por Higgsfield (3D Jutsu).

- Proyecto 3D Jutsu: https://higgsfield.ai/3d-jutsu/dc8f3cfd-af80-4145-bd6c-048a6508cd23 (revisión 14)
- Archivo editable: `blend/estadio_ucv_santa_rosa_rev14.blend` (rev 10: entorno esquemático; rev 9: sin entorno)
- Renders: carpeta `renders/`

## Sistema de coordenadas
Origen en home plate. +Y hacia el jardín central, +X hacia el jardín derecho (1B). Campo: líneas LF/RF 105,8 m, CF 117,3 m.
Según la foto satelital de Google Maps que envió Manuel, el eje home → jardín central (+Y) apunta unos 40° al este del norte: home queda al suroeste y el jardín central hacia el noreste. El entorno se modeló en coordenadas de mapa (este, norte) y se giró 40° para encajar con el estadio. La flecha `ENV_flecha_norte` y el rótulo `LBLENV_norte` marcan el norte real en la escena.

## Montaje modelado (supuestos, sin planos oficiales)
| Elemento | Posición |
|---|---|
| Tarima 24 × 16 m, 2 m de alto | frente en y = 92 m, mira a home |
| Barricada | y = 89 m (3 m del frente) |
| FOH | y = 52 m (40 m de la tarima) |
| Torres delay | x = ±26 m, y = 54 m |
| Box Premium (mesas de 10) | y 76–88,5 m |
| VIP Box (mesas de 10) | y 62–75 m |
| Campo Front E1 / E2 | y 36–61 m, divididos en x = 0 |
| Campo Back E1 / E2 | y 3–35 m |
| Gradas Palco / Zona 2 / Zona 3 | tribuna baja central / tribuna baja laterales + alta central / alta laterales |

## Tarifas publicadas (2001online, referencia)
Campo Back E1 Ref 30 · Gradas Zona 3 Ref 45 · Campo Back E2 Ref 55 · Gradas Zona 2 Ref 68 · Campo Front E1/E2 Ref 160 · Gradas Palco Ref 242 · VIP Box Ref 400 · Box Premium Ref 535.

## Entorno a 300 m a la redonda (revisión 12–14, según foto satelital)
Colección `06_ENTORNO` (`ENV_*`, `CAR_*`, `LBLENV_*`), suelo de 1400 m. Distribución tomada de la captura de Google Maps del Estadio Universitario; las medidas son aproximadas (sin levantamiento):
- Estadio Olímpico (Metropolitanos FC) pegado al oeste: pista atlética, cancha 105 × 68, dos tribunas laterales de 14 filas, techo sobre la tribuna oeste, 4 torres de luz y pizarra norte.
- Plaza Simón Bolívar entre los dos estadios (rotonda peatonal con pedestal y bancos).
- Autopista Francisco Fajardo: calzada de 34 m con 4 carriles y mediana que pasa por el sur del estadio y gira hacia el norte por el este; tres rampas (suroeste, norte y noreste) y 52 autos circulando (300 frames).
- Metro Ciudad Universitaria (cúpula) al sureste; Campo de Sóftbol UBV al suroeste; edificio UBV y C.C. Los Chaguaramos más al suroeste; Av. Neverí al sureste.
- Vía anular de acceso al Universitario (radio 108 m, lado oeste), calles secundarias, 4 estacionamientos con 170 autos, postes de alumbrado cada 45 m en la autopista y ~730 árboles.
- Vista en planta de control: `renders/planta_entorno_real.png` (norte arriba).

## Realismo (revisiones 13–14)
- Cielo físico (Sky Texture, sol a 42°), sol cálido con sombras suaves, relleno azulado, gestión de color AgX con contraste medio-alto.
- Materiales con variación procedural (asfalto, concreto, fachadas, plaza, pista, lona, carpas), vidrio espejado en edificios, autos con pintura metálica y barniz, acero metálico.
- 730 árboles con copa redondeada y 4 tonos de verde, 52 palmeras chaguaramos (plaza, anillo vial, Olímpico y sóftbol), setos en la plaza y los estacionamientos.
- Letrero "ESTADIO UNIVERSITARIO" letra por letra siguiendo la curva de la fachada detrás de home (`EST_letrero_*`).
- Renders 1080p con este look: `renders/real_*.png`.

## Dron
Objeto `DRN_dron` con hélices animadas. Vuelo de 300 frames a 24 fps (12,5 s): entra desde 300 m al sur a 125 m de altura, cruza los estacionamientos y las gradas, y termina frente a la tarima a 26 m.
Cámaras: `CAM_dron` (punto de vista del dron) y `CAM_dron_chase` (sigue al dron).
Video renderizado en Blender: `video/vuelo_dron_chase.mp4` (cámara que sigue al dron, 960×540, 24 fps, 300 frames, revisión 14 con el entorno real y el pase de realismo; EEVEE rápido sin sombras, etiquetas de medidas ocultas). Se renderizó en 8 tramos por el límite de 5 min por operación y se unió con ffmpeg.
Cámaras aéreas de contexto: `CAM_aerea_300` (sur, 330 m de altura) y `CAM_aerea_300_NE` (noreste, 300 m). Otras: `CAM_aerea`, `CAM_FOH`, `CAM_palco`, `CAM_zona3_LF`, `CAM_tarima`.

## Reel de tarifas por zona (revisión 28, 16 dic 2026)
Formato pedido por Manuel a partir de un reel de referencia (Rawayana · Monumental): recreación 3D nocturna vertical 9:16, mapa de zonas y punto de vista por zona con precio, distancia a la tarima y tamaño aparente del artista.
- Guion completo y tabla de distancias: `reel/guion_tarifas_zonas.md`.
- Cámaras `CAM_pov_*` (colección `CAM_reel`, 24 mm, 1080×1920, apuntan al centro de la tarima): `CAM_pov_box_premium` (0, 82, 1.75), `CAM_pov_vip` (0, 68, 1.75), `CAM_pov_campo_front` (−24, 40, 1.75), `CAM_pov_campo_back` (−14, 20, 1.75), `CAM_pov_zona2` (−70, 30, 9.8 sobre la fila de butacas), `CAM_pov_zona3` (−80, 20, 16), `CAM_pov_palco` (0, −20, 7).
- Look nocturno (sólo en los renders, no guardado en la escena): mundo azul oscuro con volumen (niebla 0.005), luces de escena apagadas, 5 haces del truss, 2 haces al cielo, 2 baños cálidos sobre la tarima, 6 torres del estadio, pantallas LED emisivas, AgX contraste medio-alto.
- Renders 1080×1920: `reel/renders/noche_pov_*.png`. Tiempo por vista 50–170 s en EEVEE (2 CPU); las vistas elevadas (Palco, Zona 2, Zona 3) se ven mejor que las de nivel de ojo porque el público son cápsulas low-poly.

## Pendiente de confirmar con Manuel
Posición real de la tarima, tarifas oficiales por zona, número de filas de cada tribuna y dimensiones exactas del entorno (la distribución sigue la foto satelital, pero las medidas son estimadas).
Significado de "E1/E2" en las tarifas (probablemente etapas de venta, no zonas izquierda/derecha), marca del reel y "la gran noticia" del cierre.
