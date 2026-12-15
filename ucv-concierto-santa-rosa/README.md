# Estadio Universitario UCV — Concierto Gilberto Santa Rosa (18 sep 2027)

Reconstrucción 3D a escala real (metros) hecha en Blender 5.2 alojado por Higgsfield (3D Jutsu).

- Proyecto 3D Jutsu: https://higgsfield.ai/3d-jutsu/dc8f3cfd-af80-4145-bd6c-048a6508cd23 (revisión 9)
- Archivo editable: `blend/estadio_ucv_santa_rosa_rev9.blend`
- Renders: carpeta `renders/`

## Sistema de coordenadas
Origen en home plate. +Y hacia el jardín central, +X hacia el jardín derecho (1B). Campo: líneas LF/RF 105,8 m, CF 117,3 m.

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

## Dron
Objeto `DRN_dron` con hélices animadas. Vuelo de 240 frames a 24 fps (10 s) desde detrás de home hasta la tarima.
Cámaras: `CAM_dron` (punto de vista del dron) y `CAM_dron_chase` (sigue al dron). Otras cámaras: `CAM_aerea`, `CAM_FOH`, `CAM_palco`, `CAM_zona3_LF`, `CAM_tarima`.

## Pendiente de confirmar con Manuel
Posición real de la tarima, tarifas oficiales por zona, orientación norte del estadio y número de filas de cada tribuna.
