# Plan · pasar el reel por la IA de Higgsfield partiendo del Blender

Base: las vistas y el plano héroe ya renderizados en Blender (escena revisión 28). La IA no inventa el estadio: parte de cada render como imagen de inicio, así se conservan tarima, zonas y distancias.

## Costos consultados el 16 dic 2026 (saldo actual: 1,69 créditos)
| Pieza | Modelo | Créditos |
|---|---|---|
| Vista fotorrealista 9:16 desde un render | gpt_image_2_6 (auto) | 1 |
| Vista fotorrealista 9:16 desde un render | 3d_jutsu_angles 1k / 2k | 1,25 / 2,5 |
| Video 5 s 9:16 desde un render | Seedance 2.5 480p (borrador) | 15 |
| Video 5 s 9:16 desde un render | Seedance 2.5 720p | 35 |
| Video 5 s 9:16 desde un render | Seedance 2.5 1080p | 80 |

## Paquetes
1. **Prueba** · 1 vista fotorrealista (Campo Front) · 1 crédito. Cabe en el saldo actual.
2. **Mínimo** · 8 vistas fotorrealistas (7 zonas + gancho) + 3 videos borrador de 5 s (transformación, público, gran noticia) · 8 + 45 = **53 créditos**.
3. **Recomendado** · 8 vistas a 2k (20) + 3 videos a 720p (105) · **125 créditos**.
4. **Máximo** · 8 vistas a 2k (20) + 7 videos a 720p, uno por zona (245) · **265 créditos**.

Los textos, precios, música y cortes se mantienen en el compositor (`motor/`): solo se cambian los fondos por las tomas de IA. El costo del compositor sigue en $0.

## Versión cinematográfica 1080p (pedido de Manuel, 16 dic 2026)
Modelo propuesto: **Cinema Studio 4.0** de Higgsfield (cámara, lente, género y color de cine), 9:16, 1080p, con cada render de Blender como primer cuadro. Alternativa con el mismo precio: Seedance 2.5 a 1080p.

| Pieza | Créditos |
|---|---|
| Toma de 5 s a 1080p (Cinema Studio 4.0 o Seedance 2.5) | 80 |
| Toma de 4 s a 1080p (Cinema Studio 4.0) | 64 |
| Cuadro clave fotorrealista 2k 9:16 (gpt_image_2_6) | 1,75 |
| Borrador opcional de Seedance 480p para aprobar el movimiento | 15 |

| Paquete | Tomas a 1080p | Créditos aprox. |
|---|---|---|
| A · Solo el gancho | Transformación día → concierto, 5 s | 82 |
| B · Mínimo | Transformación 5 s + público 4 s + gran noticia 4 s | 213 |
| C · Completo | B + las 7 zonas a 4 s cada una (10 tomas) | 674 |

Cinema Studio Video v2 en modo pro cuesta 10 créditos por 5 s, pero su ficha no dice la resolución de salida; no se propone para 1080p hasta comprobarlo.

## Alternativa en MuAPI (consultado 16 dic 2026)
Saldo MuAPI: $16,78. Seedance 2.5 imagen a video 1080p: $0,85 por segundo (muapi.ai, página de precios de Seedance 2.5). Cinema Studio 4.0 no está en MuAPI.

| Paquete | Segundos a 1080p | Costo en MuAPI |
|---|---|---|
| A · Solo el gancho | 5 | $4,25 |
| B · Mínimo | 13 | $11,05 |
| C · Completo | 41 | $34,85 |
