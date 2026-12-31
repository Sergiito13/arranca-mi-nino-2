# Estilo visual y presentación (referencia: Forza Horizon)

Decisión de Sergio, 31 de diciembre de 2026: la capa visual y de
presentación sigue el estilo Forza Horizon. El mapa sigue calcado 1:1 de
La Palma y la física sigue seria (semi-simulador, controles tipo Euro
Truck). No se copia conducción arcade ni eventos de festival: se copia el
acabado.

## Qué significa en la práctica

- **Luz y cielo espectaculares**: sol cálido, cielo con nubes volumétricas
  o de alta calidad, hora dorada como luz insignia, sombras suaves y
  ambiente con niebla ligera en los barrancos. El tramo debe verse como la
  foto real en su mejor luz, no plano ni gris.
- **Color vivo pero natural**: verdes de platanera, ocre de tierra seca,
  negro volcánico y azul de mar saturados con gusto, sin caer en dibujo.
  Corrección de color con contraste suave y negros no aplastados.
- **Coches protagonistas**: pintura con reflejos del entorno, cristales con
  reflejo, llantas y faros detallados, suciedad ligera de carretera. La
  cámara de tercera persona es baja, cercana y con sensación de velocidad:
  campo de visión que se abre al acelerar, vibración sutil, desenfoque de
  movimiento en los bordes.
- **Carretera con acabado premium**: asfalto con textura PBR, marcas
  nítidas, guardarraíles metálicos con reflejo, señales legibles. Lo
  cercano súper top según `docs/rendimiento.md`.
- **Interfaz limpia estilo Horizon**: tipografía moderna, velocímetro
  minimalista, minimapa claro, menús con el coche de fondo en un mirador,
  pantallas de carga con foto del tramo. Nada de interfaz de simulador
  viejo.
- **Presentación**: modo foto, cámara libre en miradores, radio con
  emisoras, clima dinámico por lugar (método Strada) y ciclo día/noche con
  farolas y faros que se noten.
- **Sonido con presencia**: motor sintetizado por vehículo, viento con la
  velocidad, neumático sobre asfalto, cuneta y tierra diferenciados.

## Lo que no cambia

- Mapa literal: parking de abajo → Mirador del Time calcado, con peraltes
  y cunetas reales del LiDAR y referencias fotográficas por punto.
- Física seria a 120 Hz, peso real de cada vehículo, primera y tercera
  persona, intermitentes y controles completos.
- Presupuesto de rendimiento de `docs/rendimiento.md`: 60 fps en el Razer
  con resolución y sombras adaptativas. El acabado Horizon se consigue con
  luz, materiales y cámara, no quemando triángulos en el fondo.
