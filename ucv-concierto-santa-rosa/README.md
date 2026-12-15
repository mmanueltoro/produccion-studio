# Estadio Universitario UCV — Concierto Gilberto Santa Rosa (18 sep 2027)

Reconstrucción 3D a escala real (metros) hecha en Blender 5.2 alojado por Higgsfield (3D Jutsu).

- Proyecto 3D Jutsu: https://higgsfield.ai/3d-jutsu/dc8f3cfd-af80-4145-bd6c-048a6508cd23 (revisión 10)
- Archivo editable: `blend/estadio_ucv_santa_rosa_rev10.blend` (rev 9 sin entorno: `blend/estadio_ucv_santa_rosa_rev9.blend`)
- Renders: carpeta `renders/`

## Sistema de coordenadas
Origen en home plate. +Y hacia el jardín central, +X hacia el jardín derecho (1B). Campo: líneas LF/RF 105,8 m, CF 117,3 m.
Se asume +Y ≈ norte (orientación no verificada contra plano).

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

## Entorno a 300 m a la redonda (revisión 10, esquemático)
Colección `ENV_*`, suelo de 1100 m. Ubicaciones aproximadas tomadas de mapas públicos, no de un levantamiento:
- Estadio Olímpico: centro (−150, 235), elipse, 16 filas, techo oeste, 4 torres de luz.
- Autopista Francisco Fajardo: dos calzadas en y = 181 y y = 199 (14 m c/u) con separador.
- Jardín Botánico: franja verde y 210–520 con laguna, senderos, 3 invernaderos y ~420 árboles.
- Vías: Av. Sur (y = −110), Av. Este (x = 190), Av. Oeste (x = −310), calles secundarias y vía de acceso.
- Estacionamientos: oeste (−300…−140, −100…60), este (128…180, −100…140), sur (30…120, −130…−60), norte (−120…−40, 130…160), NE (200…275, 100…165). 1 471 vehículos, ~110 circulando.
- Edificios: bloques sur de 3–8 pisos, torres este de 7–20 pisos, bloques NE, facultades oeste, edificio NO.
- Complejo deportivo SO (pista, piscina, gimnasio), postes de alumbrado, 670 árboles.

## Dron
Objeto `DRN_dron` con hélices animadas. Vuelo de 300 frames a 24 fps (12,5 s): entra desde 300 m al sur a 125 m de altura, cruza los estacionamientos y las gradas, y termina frente a la tarima a 26 m.
Cámaras: `CAM_dron` (punto de vista del dron) y `CAM_dron_chase` (sigue al dron).
Cámaras aéreas de contexto: `CAM_aerea_300` (sur, 330 m de altura) y `CAM_aerea_300_NE` (noreste, 300 m). Otras: `CAM_aerea`, `CAM_FOH`, `CAM_palco`, `CAM_zona3_LF`, `CAM_tarima`.

## Pendiente de confirmar con Manuel
Posición real de la tarima, tarifas oficiales por zona, orientación norte del estadio, número de filas de cada tribuna y geometría real del entorno (Olímpico, autopista, edificios).
