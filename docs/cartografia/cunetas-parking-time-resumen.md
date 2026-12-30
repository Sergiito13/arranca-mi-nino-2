# Cunetas y desagues laterales parking de abajo → Mirador del Time (LiDAR PNOA 3ª cobertura)

Estaciones cada 10 m: 802 (8015 m), dos lados por estacion, 1604 filas. Lado en sentido subida.

## Conteo por tipo y lado

| Tipo | Izquierda | Derecha | Total | % filas |
|---|---:|---:|---:|---:|
| cuneta_hormigon | 48 | 67 | 115 | 7.2 % |
| cuneta_tierra | 24 | 41 | 65 | 4.1 % |
| sin_cuneta_muro | 173 | 447 | 620 | 38.7 % |
| sin_cuneta_guardarrail_barranco | 462 | 135 | 597 | 37.2 % |
| apartadero_o_explanada | 53 | 72 | 125 | 7.8 % |
| sin_datos | 42 | 40 | 82 | 5.1 % |

- izquierda: cuneta en 72 de 802 estaciones (9.0 % del tramo, ~720 m).
- derecha: cuneta en 108 de 802 estaciones (13.5 % del tramo, ~1080 m).

## Cunetas detectadas

- Profundidad: mediana 0.26 m, media 0.27 m, maxima 0.72 m.
- Ancho: mediana 1.00 m, media 1.08 m, maximo 4.50 m.

Mas profundas:

| Distancia m | Lado | Tipo | Profundidad m | Ancho m | Dist. eje m |
|---:|---|---|---:|---:|---:|
| 3590 | derecha | cuneta_tierra | 0.72 | 3.00 | 6.25 |
| 1760 | izquierda | cuneta_tierra | 0.63 | 3.00 | 0.75 |
| 6780 | derecha | cuneta_tierra | 0.63 | 2.50 | 4.75 |
| 4410 | izquierda | cuneta_tierra | 0.61 | 4.50 | 6.25 |
| 3070 | izquierda | cuneta_tierra | 0.47 | 1.00 | 6.25 |
| 5080 | derecha | cuneta_tierra | 0.47 | 3.00 | 4.75 |
| 4480 | derecha | cuneta_hormigon | 0.46 | 2.50 | 3.75 |
| 5120 | derecha | cuneta_hormigon | 0.45 | 1.00 | 4.75 |
| 5790 | derecha | cuneta_hormigon | 0.45 | 1.00 | 4.25 |
| 2610 | derecha | cuneta_hormigon | 0.44 | 4.50 | 5.25 |

Confianza: alta 389, media 998, baja 217 de 1604 filas.

## Metodo

Clases suelo (2) y puentes (17) de las 7 teselas PNOA 2023 CANAR NPC02 ya
descargadas. En cada estacion se ajusta el plano de calzada como en
calcular_peraltes.py (banda longitudinal ±5 m, ancho por bins contiguos con
residuo mediano <0,18 m) y se toma el borde estimado de cada lado. El perfil
transversal es la mediana del residuo al plano de calzada extrapolado, en
bins de 0,25 m desde el borde hasta 4,5 m fuera. Cuneta = depresion de al
menos 0,18 m junto al asfalto con recuperacion de al menos 0,12 m despues
del fondo (somera: 0,12/0,08 m). Muro/talud = el terreno sube pegado al
borde sin depresion previa. Guardarrail/barranco = caida continua sin fondo
definido (la profundidad en esas filas es la caida a 4 m, no una cuneta).
Apartadero/explanada = superficie plana ancha fuera del borde o calzada muy
ancha. Ancho de cuneta = extension contigua con residuo < -0,09 m;
profundidad = fondo respecto al plano de calzada en el borde.

## Limitaciones honestas

- El LiDAR da geometria, no material: cuneta_hormigon es solo «perfil muy
  regular y poca dispersion», con confianza media como maximo. Una cuneta
  de tierra limpia puede parecer hormigon y al reves si hay hierba o
  sedimento. Hay que confirmar el material con las fotos.
- El borde de calzada es estimado y la ruta OSM puede ir desplazada ~1 m
  del eje real: dist_eje_punto_bajo_m hereda ese error.
- Vegetacion baja clasificada como suelo, coches aparcados (clase 64,
  descartados, pueden dejar huecos junto al borde; se avisa en la nota) y
  curvas cerradas (la banda longitudinal mezcla el tramo vecino; confianza
  rebajada y nota) pueden falsear perfiles sueltos.
- Una cuneta tapada por vegetacion o llena de sedimento puede no verse
  como depresion; y una rodera o un arcen de tierra rebajado puede parecer
  cuneta somera. Las filas de confianza baja son para revisar con foto.
- El guardarrail en si no se detecta: sin_cuneta_guardarrail_barranco
  significa «cae sin fondo», haya o no guardarrail.

