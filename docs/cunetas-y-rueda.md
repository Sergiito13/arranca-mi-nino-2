# Cunetas, desagües laterales y rueda fuera del asfalto

Datos: `docs/cartografia/cunetas-parking-time.csv` (802 estaciones cada
10 m, dos lados en sentido subida) y su resumen
`docs/cartografia/cunetas-parking-time-resumen.md`, sacados del LiDAR PNOA
3ª cobertura. Cada fila dice qué hay fuera del borde de calzada en ese
punto: cuneta de hormigón o de tierra con su ancho, profundidad y distancia
del eje al fondo; muro/talud pegado; caída a barranco; apartadero o
explanada; o sin datos. Confianza alta/media/baja por fila: las de
confianza baja se revisan contra foto antes de modelarlas como seguras, y
el material (hormigón/tierra) es probable, no confirmado por el LiDAR.

## Modelado

- La cuneta se modela **solo donde la tabla dice que existe**, en su lado,
  con el ancho y la profundidad de la tabla, interpolando entre estaciones
  vecinas para que sea continua y no una serie de hoyos sueltos. Donde la
  tabla dice muro, barranco o apartadero, no se inventa cuneta.
- Perfil en V o U según el tipo: hormigón regular y con bordes definidos;
  tierra más irregular, con hierba y sedimento donde la foto lo muestre.
- La cuneta es geometría real con colisión, no una textura pintada sobre
  suelo plano. Nada de suelo plano invisible fuera del asfalto: el terreno
  lateral (cuneta, arcén, talud, explanada) tiene su altura real y la
  rueda lo nota.
- En lluvia, el agua corre por la cuneta siguiendo la pendiente
  longitudinal de la carretera, se acumula en el fondo y cruza solo donde
  en la realidad cruza (pasos y salidas). Sin cuneta, el agua baja por el
  talud o cae al barranco según el lado.

## Física rueda a rueda

- Cada rueda lee la altura real del suelo bajo ella (raycast/suspensión
  por rueda a 120 Hz), también fuera del asfalto.
- Al meter la goma en la cuneta se tiene que notar: la suspensión se hunde
  de ese lado según la profundidad de la tabla, la carrocería se inclina,
  el volante tira hacia fuera, suena el golpe y el coche se descoloca. Al
  salir, el bordillo de la cuneta ofrece resistencia real: no se sale
  gratis ni se atraviesa como si no estuviera.
- Entrada fuerte o de canto contra el borde de la cuneta: riesgo de
  pinchazo y de daño de llanta/dirección, como un bordillazo en Strada.
  Entrada suave a poca velocidad: solo hundimiento, ruido y tirón.
- En apartadero/explanada la rueda rueda plano pero con menos agarre que
  en asfalto (tierra/picón según la foto); contra muro o talud, golpe y
  daño según velocidad; hacia el barranco manda el guardarraíl donde lo
  haya, y donde no, la caída es real.

## Verificación

- Capturas en 5-6 estaciones con cuneta clara de la tabla, comparadas con
  la foto real del mismo punto: lado, ancho y profundidad tienen que
  coincidir.
- Prueba de conducción: meter una rueda en la cuneta a 20 y a 50 km/h y
  reportar hundimiento, tirón de volante y daño; y la misma maniobra en
  un tramo sin cuneta, donde no debe pasar nada de eso.
