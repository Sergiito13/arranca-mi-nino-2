# Presupuesto de rendimiento (método Strada)

Objetivo: 60 fps estables conduciendo en el PC de Sergio (Razer, RTX 3070 Ti),
con lo cercano súper top y el fondo ligero. Como Strada, el juego se ajusta
solo para ir siempre suave: si cae el rendimiento, baja resolución interna,
sombras y reflejos antes de tocar el detalle cercano.

## Límites

- **Fotogramas**: 60 fps estables conduciendo el tramo parking → Mirador del
  Time. Resolución interna adaptativa entre el 100 % y el 70 %; sombras y
  reflejos con escalones de calidad automáticos.
- **Triángulos en pantalla**: máximo unos 3 millones. Calidad por distancia:
  hasta 60 m detalle completo (carretera, marcas, señales, muros,
  guardarraíles, casas, vehículos); de 60 a 250 m detalle medio; más allá,
  fondo low poly cuidado con silueta y color correctos.
- **Objetos dibujados (draw calls)**: máximo unos 1.500 a la vez.
  Vegetación, postes, reflectores e hitos van instanciados (MultiMesh):
  una misma malla repetida mil veces cuesta casi como una.
- **Texturas**: máximo 1,5 GB en memoria gráfica. Tamaños por distancia:
  carretera y señales cercanas a 2K, detalle medio a 1K, fondo a 512.
- **Sombras**: solo cerca, hasta unos 120 m. El fondo no proyecta sombra.
- **Carga por trozos**: el tramo se divide en celdas de 250 m; solo están
  cargadas las de alrededor del vehículo, unos 750 m por delante y por
  detrás. Los 8 km nunca están enteros en memoria.
- **Física**: 120 Hz, separada de los gráficos, para que la conducción se
  sienta igual aunque baje un fotograma.

## Reglas

- Si algo se pasa del presupuesto, se recorta fondo antes que carretera.
  Lo cercano no se toca para salvar fps: primero resolución adaptativa,
  sombras y reflejos.
- Nada de miles de nodos sueltos: mallas fusionadas por material,
  colisiones simples, LOD por distancia con cambios invisibles en marcha.
- Cada entrega reporta números medidos en los puntos fijos de comparación:
  fps medio y mínimo, triángulos y objetos dibujados. «Va fluido» sin
  medir no vale.
