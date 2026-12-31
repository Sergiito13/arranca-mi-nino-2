# ¡ARRANCA, MI NIÑO! 2

Diseño y funcionamiento del menú principal. Documento de Sergio, 31 de
diciembre de 2026. Referencia visual canónica:
`docs/referencias/menu-principal-oficial.jpg`.

## 1. Visión general

Quiero un videojuego de conducción ambientado en La Palma, con una
presentación cinematográfica, deportiva y premium, propia de un gran
estudio. El menú principal debe formar parte de la experiencia del juego,
no parecer una pantalla independiente con una fotografía de fondo.

La identidad visual estará basada en Liquid Glass, transparencias,
tipografía deportiva, iluminación cálida y animaciones elegantes.

## 2. Escenario del menú

El fondo será una escena tridimensional en tiempo real del mirador del
Time, con vistas al Valle de Aridane y al paisaje de La Palma.

La cámara mostrará el vehículo del jugador estacionado en el mirador, con
una perspectiva cinematográfica de tres cuartos. Habrá movimientos lentos
de cámara, iluminación ambiental, reflejos sobre la carrocería y elementos
naturales en movimiento.

El menú no utilizará una imagen diferente para cada vehículo. Existirá un
escenario reutilizable donde se podrá mostrar cualquier coche del
catálogo, aunque lleguemos a tener 400 vehículos.

## 3. Vehículo activo y persistencia

El juego recordará cuál es el vehículo activo del jugador entre sesiones.

Por ejemplo:

1. El jugador conduce un Tesla.
2. Entra en el garaje y selecciona otro vehículo.
3. Ese vehículo pasa a ser su vehículo activo.
4. Si regresa al menú principal, verá automáticamente el nuevo coche
   estacionado en el mirador.
5. Cuando cierre y vuelva a abrir el juego, aparecerá ese mismo coche,
   conservando su configuración guardada.

Cada vehículo utilizará su propio modelo 3D, dimensiones reales, color y
accesorios disponibles. No existirán fondos duplicados.

## 4. Al iniciar el juego

1. Aparece el logotipo de los estudios responsables del videojuego.
2. La imagen se funde suavemente hacia el mirador del Time.
3. Se muestra el vehículo activo con una iluminación cinematográfica.
4. La cámara realiza un movimiento lento para mostrar sus formas.
5. Aparece el título «¡Arranca, mi niño! 2».
6. Las opciones del menú aparecen progresivamente, con transiciones suaves.

El jugador podrá omitir la presentación inicial. No deberá esperar una
introducción larga cada vez que abra el juego.

## 5. Diseño de la interfaz

El menú estará situado a la izquierda, dejando libre la zona donde
aparecen el coche y el paisaje.

Opciones principales:

* Continuar
* Nueva partida
* Garaje
* Ajustes
* Créditos
* Salir

La opción seleccionada tendrá un efecto Liquid Glass con transparencia,
reflejos sutiles en los bordes y un pequeño acento verde lima. Las
restantes opciones tendrán menor protagonismo visual.

Toda la interfaz estará adaptada a PC, con navegación mediante teclado y
ratón. El desplazamiento entre opciones será fluido, con animaciones y
sonidos discretos.

## 6. Experiencia al pulsar Continuar

Este será uno de los momentos más importantes de la presentación.

1. El jugador pulsa Continuar o hace clic sobre la opción.
2. El botón responde con una animación de cristal y luz.
3. El logotipo y las opciones desaparecen progresivamente.
4. Las luces del vehículo se encienden.
5. Se escucha el arranque correspondiente al vehículo: eléctrico, gasolina
   o diésel.
6. La cámara se aproxima al coche con un movimiento cinematográfico.
7. Mientras sucede la animación, el juego recupera la última partida y
   prepara el escenario de conducción.
8. La cámara pasa suavemente a la perspectiva habitual del jugador.
9. Aparece progresivamente el HUD de conducción transparente.
10. El jugador recibe el control del coche y comienza a conducir.

La transición debe sentirse épica, natural y continua, evitando pantallas
negras prolongadas o cortes bruscos.

Si la partida estaba guardada en otro punto de La Palma, la transición
llevará al jugador a su ubicación guardada. El mirador es el escenario de
presentación del menú, no un lugar al que el juego deba teletransportarlo
cada vez que continúa.

La animación podrá saltarse y nunca deberá alterar el progreso, el estado
del vehículo ni su posición guardada.

## 7. Nueva partida

Si todavía no existe una partida guardada, Continuar estará deshabilitado
y Nueva partida será la acción principal.

Al crear una nueva partida, el juego presentará el vehículo inicial y
comenzará la experiencia mediante una transición cinematográfica similar.
Si ya existe progreso, se solicitará confirmación antes de sobrescribirlo.

## 8. Garaje

El garaje permitirá visualizar y seleccionar los vehículos disponibles en
3D.

Cada coche podrá inspeccionarse desde diferentes ángulos, utilizando una
cámara giratoria y mostrando sus características y prestaciones
disponibles.

Cuando el jugador confirme una selección, ese coche quedará guardado como
vehículo activo y aparecerá también en el escenario del menú principal.

La estética del garaje seguirá el mismo lenguaje visual premium, deportivo
y transparente.

## 9. Ajustes y pantallas secundarias

Todas las pantallas deberán mantener una identidad visual coherente:

* Gráficos y rendimiento.
* Resolución y pantalla.
* Sonido.
* Controles.
* Accesibilidad.
* Créditos.
* Confirmación de salida.

Los paneles secundarios utilizarán Liquid Glass, sin ocultar
innecesariamente el fondo. No se introducirán opciones visuales de
mecánicas que todavía no existan.

## 10. Guardado y regreso al menú

Al regresar desde la conducción al menú principal, el juego conservará el
progreso, el vehículo activo, su estado y la última ubicación válida,
conforme al sistema de guardado.

La interfaz del menú volverá a mostrar el coche activo en el mirador. Al
pulsar Continuar se recuperará la partida, independientemente de dónde se
hubiese detenido el jugador.

## 11. Rendimiento

El menú debe ser visualmente espectacular, pero eficiente. Se reutilizarán
modelos, materiales y recursos del videojuego. Solo se cargará el vehículo
necesario para la presentación, sin mantener simultáneamente todo el
catálogo en memoria.

El objetivo será mantener una experiencia fluida a 60 FPS, ajustando la
calidad visual al hardware y evitando efectos de transparencia
excesivamente costosos.

## 12. Identidad final

Quiero que arrancar el juego transmita la misma sensación de emoción que
abrir un videojuego de conducción de gran presupuesto.

La Palma, el coche elegido por el jugador, el paisaje y la conducción
serán los protagonistas. Todo debe sentirse conectado: desde el menú
principal hasta el momento exacto en que el jugador toma el control del
vehículo.

Este documento define la experiencia deseada y la dirección artística del
menú. No constituye todavía una orden de implementación.
