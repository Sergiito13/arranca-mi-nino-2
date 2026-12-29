# ¡Arranca, mi niño!

Medio simulador de conducción en La Palma calcada a escala 1:1, en Godot para PC.

## Visión

- Mundo abierto de La Palma real: carreteras, pueblos, casas y horizonte en su sitio.
- Física pesada y realista por tipo de vehículo, con ficha de 111 parámetros reales.
- Primera y tercera persona, intermitentes y controles completos tipo Euro Truck: volante, ratón y flechas.
- Trabajos: guaguas, taxi, repartos en camión, recogida de plátanos y más.
- Método Strada: física a 120 Hz, clima atado a lugares, sonido sintetizado y tests.
- Método de referencias: cada tramo se compara captura contra foto real hasta que no se vea falso.

## Primer tramo

Solo del parking al Mirador del Time, perfecto y literal, con baches y detalles de carretera.
No se expande el mapa hasta que ese tramo esté aprobado.

## Reglas

- Escala 1:1 siempre. Medidas reales en metros.
- Realista estilizado con detalle donde se mira, carretera, señales, vehículos e
  interiores, y low poly cuidado en fondo, montaña y vegetación lejana.
  Proporciones reales, colores vivos naturales, luz cálida, sombras suaves.
- Distintivos que evocan la marca real con una alteración sutil, nunca el logo exacto.
- Nada se da por hecho sin captura en el motor o prueba de conducción medida.
- Presupuesto cero.

## Estructura

- `game/world/` mapa por tramos y zonas, con su cartografía y referencias.
- `game/vehicles/` un vehículo por carpeta, con su ficha de 111 parámetros.
- `game/physics/` física separada y testeable.
- `game/ui/` HUD, menús y cámaras.
- `game/audio/` sonido sintetizado y grabaciones propias.
- `docs/` visión, decisiones y comparaciones captura contra foto.
- `tests/` pruebas medibles de conducción y física.
- `tools/` scripts de cartografía, referencias y generación.
- `assets/` modelos, texturas y licencias.
