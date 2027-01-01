# Mapa del mundo — diseño oficial

Diseño de Sergio, 1 de enero de 2027. Referencias visuales canónicas:
`docs/referencias/mapa-oficial-isla.jpg` (isla completa) y
`docs/referencias/mapa-oficial-zoom.jpg` (zoom a pueblo). Mismo lenguaje
Liquid Glass, transparencias, acento verde lima y tipografía deportiva que
el menú principal (`docs/menu-principal.md`) y el HUD (`docs/ui.md`).
Las ubicaciones salen del catálogo real de 150 puntos
(`docs/cartografia/catalogo/`); el mapa del juego se dibuja desde los datos
reales, las imágenes de referencia fijan el estilo, no la geografía.

## Estructura de la pantalla

- Arriba a la izquierda: logotipo «¡Arranca, mi niño! 2» y título
  «MAPA DEL MUNDO» con la zona actual debajo (LA PALMA, o el municipio al
  acercar, p. ej. LOS LLANOS DE ARIDANE) y botón «← La Palma» para volver
  al nivel isla.
- Arriba en el centro: pestañas MAPA, MISIONES, GARAJE y PROGRESO en una
  pastilla Liquid Glass; la activa en verde lima.
- A la izquierda: panel de filtros por categoría con casillas y color
  propio por categoría: Todos · 150, Guaguas, Taxis, Garajes, Talleres,
  Repartos, Miradores, Competiciones y Servicios.
- Abajo a la izquierda: brújula norte, controles de zoom +/− y escala
  gráfica que cambia con el zoom (km en isla, m en pueblo).
- Abajo a la derecha: ayudas «Rueda del ratón Zoom», «Arrastrar Mover»,
  «Esc Volver».

## Dos niveles de zoom

1. **Isla completa**: La Palma entera con relieve y costa real sobre mar
   azul oscuro. Las ubicaciones se agrupan por municipio o zona con
   pastillas de iconos de categoría y conteo (p. ej. Santa Cruz de La
   Palma con 6). Etiquetas de lugares: Garafía, Barlovento, Puntallana,
   Santa Cruz de La Palma, El Paso, Los Llanos de Aridane, Tazacorte,
   Fuencaliente, Aeropuerto, Roque de los Muchachos, Caldera de
   Taburiente, Tajogaite, Cumbre Vieja.
2. **Zoom a pueblo**: calles, manzanas y tejados reconocibles, cada
   ubicación con su etiqueta de nombre (Estación de Guaguas de Los
   Llanos, Parada de Taxis, Oficina de Correos, Hotel Valle Aridane,
   Taller Lolo, Toyomotor, El Nuevo Almacén) y su icono de categoría.

## Ruta y selección

- La ruta marcada se dibuja en verde lima luminoso sobre la carretera
  real, con flecha de posición y sentido del jugador y rombo de destino.
- Al seleccionar una ubicación aparece a la derecha una tarjeta Liquid
  Glass con foto del lugar, nombre, categoría y tipo, botón principal
  verde «Establecer ruta» y, cuando tenga misiones, botón secundario
  «Ver misiones».

## Reglas

- Iconos de línea con color por categoría, pequeños y legibles; nada de
  marcadores genéricos enormes.
- Los filtros muestran u ocultan categorías enteras; «Todos · 150»
  refleja el total del catálogo.
- El agrupado por zona se deshace al acercar: nunca se pierden
  ubicaciones, solo se agrupan.
- Sin radio y sin motivos decorativos; premium, limpio y legible a
  cualquier zoom.

## Tabla oficial de filtros

Aprobada por Sergio el 1 de enero de 2027. El diseño tiene 8 filtros y el
catálogo 17 categorías; cada categoría queda asignada a un solo filtro
para que ninguna ubicación se pierda al filtrar:

| Filtro del mapa | Categorías del catálogo | Puntos |
| --- | --- | ---: |
| Guaguas | Paradas de guagua (30) + Estaciones de guaguas (5) | 35 |
| Taxis | Paradas de taxi (15) | 15 |
| Garajes | Garajes del jugador (8) + Aparcamientos públicos (10) | 18 |
| Talleres | Talleres de reparación y personalización (6) + Concesionarios (4) + Bases de asistencia y grúas (4) | 14 |
| Repartos | Almacenes y centros de reparto (10) + Fincas y empaquetadoras de plátanos (8) + Puntos de traslado de puerto y aeropuerto (5) | 23 |
| Miradores | Miradores (10) + Lugares turísticos (8) | 18 |
| Competiciones | Puntos de competición (6) + Desafíos de conducción (8) | 14 |
| Servicios | Centros de servicios públicos (5) + Hoteles y alojamientos (8) | 13 |
| **Todos** | **17 categorías** | **150** |

Regla: el filtro actúa sobre el grupo, pero el icono y la tarjeta de cada
ubicación conservan su categoría exacta del catálogo. Así «Todos · 150»
cuadra siempre.
