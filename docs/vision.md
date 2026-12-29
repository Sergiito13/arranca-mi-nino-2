# Visión y método

## Qué es

«¡Arranca, mi niño!» es un medio simulador de conducción en mundo abierto de La Palma,
calcada a escala 1:1, en Godot para PC. No se vende: se hace por gusto y por oficio.

## Método Strada

- Física actualizada a 120 Hz, separada del render.
- Clima atado a lugares de la carretera, no a un temporizador.
- Sonido de motor sintetizado en vivo según revoluciones, acelerador y marcha.
- Tests automáticos de física y conducción medible.

## Método de referencias

- Declarar antes de construir: tramo, hora, luz, dirección de arte y cámara héroe.
- Fotos reales por punto fijo del tramo, de día, con coordenadas.
- Construir por sistemas: terreno, carretera, muros y vallas, casas, vegetación, señales.
- Capturar en puntos fijos y comparar contra la foto real del mismo punto y ángulo.
- Corregir todo lo que se vea falso antes de avanzar. Máximo dos rondas por sistema
  antes de cambiar de enfoque.

## Orden de trabajo

1. Tramo parking → Mirador del Time, perfecto y literal.
2. Un vehículo con su ficha de 111 parámetros y conducción pesada realista.
3. Aprobación del tramo. Solo entonces expandir el mapa.
4. Trabajos: guagua, taxi, camión, plátanos.
