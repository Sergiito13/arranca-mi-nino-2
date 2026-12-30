# Peraltes parking de abajo → Mirador del Time (LiDAR PNOA 3ª cobertura)

## Teselas

| Fichero | MB | Puntos totales | Puntos suelo/puente junto a la ruta |
|---|---:|---:|---:|
| PNOA_2023_CANAR_212-3174_H28_NPC02.laz | 70.4 | 8584819 | 125133 |
| PNOA_2023_CANAR_212-3175_H28_NPC02.laz | 67.1 | 8379755 | 249959 |
| PNOA_2023_CANAR_212-3176_H28_NPC02.laz | 68.8 | 8580740 | 92549 |
| PNOA_2023_CANAR_212-3177_H28_NPC02.laz | 71.1 | 8860774 | 8572 |
| PNOA_2023_CANAR_213-3174_H28_NPC02.laz | 86.0 | 10126442 | 0 |
| PNOA_2023_CANAR_213-3175_H28_NPC02.laz | 68.3 | 8220940 | 126763 |
| PNOA_2023_CANAR_213-3176_H28_NPC02.laz | 64.8 | 7906558 | 75145 |

## Resultado

- Estaciones cada 10 m: 802 (8015 m de ruta)
- Fuente lidar: 799 (99.6 %); norma: 3
- Peralte lidar: min -9.97 %, max 7.98 %, media -0.11 %, media |peralte| 2.56 %
- Altura eje: inicio 78.7 m, final 543.3 m (perfil previo: 78 → 542 m)
- Salto maximo de peralte entre estaciones vecinas: 6.65 %

## Peraltes mas fuertes

| Distancia m | Peralte % | Ancho m | Puntos |
|---:|---:|---:|---:|
| 3490 | -9.97 | 9.5 | 350 |
| 3480 | -9.71 | 9.0 | 388 |
| 3500 | -9.20 | 9.0 | 400 |
| 6090 | -8.97 | 10.5 | 524 |
| 3470 | -8.74 | 6.0 | 256 |
| 6100 | -8.71 | 13.5 | 700 |
| 6080 | -8.50 | 8.5 | 491 |
| 180 | 7.98 | 12.0 | 375 |

## Metodo y limitaciones

Clases suelo (2) y puentes (17); banda longitudinal ±5 m por estacion; ancho estimado por bins laterales de 0,5 m contiguos cuyo residuo mediano al plano de calzada es <0,18 m (excluye muros y arcenes de tierra); ajuste robusto IRLS retranqueado 0,25 m de cada borde; peralte suavizado con ventana de 5 estaciones (50 m), bruto en la nota del CSV. Signo: positivo si la calzada cae hacia la izquierda en sentido subida. Huecos sin calzada valida marcados fuente=norma con peralte por radio de curva. La ruta OSM puede ir desplazada ~1 m del eje real: el ancho es aproximado y en curvas cerradas la banda puede mezclar el tramo vecino; revisar estaciones con rms alto.
