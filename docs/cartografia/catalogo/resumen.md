# Catálogo de ubicaciones de La Palma — resumen

Total: **150** ubicaciones (121 REAL, 29 PROPUESTA PARA EL JUEGO). Fecha de comprobación: 2026-12-31. Coordenadas WGS84.

## Cantidades por categoría

| Categoría | Objetivo | Total | REAL | PROPUESTA |
|---|---:|---:|---:|---:|
| Paradas de guagua | 30 | 30 | 30 | 0 |
| Estaciones de guaguas | 5 | 5 | 2 | 3 |
| Paradas de taxi | 15 | 15 | 15 | 0 |
| Aparcamientos públicos | 10 | 10 | 10 | 0 |
| Garajes del jugador | 8 | 8 | 0 | 8 |
| Talleres de reparación y personalización | 6 | 6 | 6 | 0 |
| Concesionarios | 4 | 4 | 4 | 0 |
| Miradores | 10 | 10 | 10 | 0 |
| Lugares turísticos | 8 | 8 | 8 | 0 |
| Almacenes y centros de reparto | 10 | 10 | 10 | 0 |
| Fincas y empaquetadoras de plátanos | 8 | 8 | 8 | 0 |
| Centros de servicios públicos | 5 | 5 | 5 | 0 |
| Puntos de traslado de puerto y aeropuerto | 5 | 5 | 5 | 0 |
| Puntos de competición | 6 | 6 | 0 | 6 |
| Desafíos de conducción | 8 | 8 | 0 | 8 |
| Bases de asistencia y grúas | 4 | 4 | 0 | 4 |
| Hoteles y alojamientos | 8 | 8 | 8 | 0 |

## Déficits y propuestas explicados

- **Estaciones de guaguas**: en OpenStreetMap solo constan 2 con `amenity=bus_station` (Los Llanos y Hospital). TILP confirma estación en Santa Cruz de La Palma (Avda. Los Indianos 14) y Los Llanos (calle Ramón Pol) en tilp.es, pero sin coordenada verificable en la fuente consultada; por eso Santa Cruz, El Paso y Puntagorda van como PROPUESTA sobre el núcleo real, con confianza baja, hasta verificar coordenada exacta.
- **Garajes del jugador (8)**: propuesta por diseño, sobre aparcamientos reales existentes; no son garajes públicos.
- **Competición (6) y desafíos (8)**: actividades ficticias propuestas sobre miradores/núcleos reales; no son eventos oficiales documentados. Trazados cerrados al tráfico durante el evento.
- **Bases de asistencia y grúas (4)**: propuestas sobre estaciones de servicio reales; no consta que sean bases de grúas.
- El resto de categorías se cubrió con lugares reales de OpenStreetMap. Paradas de taxi: 15 reales en OSM, la mayoría sin nombre en la fuente (se indica así, no se inventa nombre).

## Fuentes, licencias y método

- OpenStreetMap vía Overpass API (consultas por etiquetas en el bounding box de La Palma), datos © colaboradores de OpenStreetMap bajo licencia ODbL; atribución obligatoria al reutilizar.
- Municipios asignados por polígonos administrativos OSM `admin_level=8` (14 municipios).
- Contexto de guaguas contrastado en Transportes Insular La Palma (https://www.tilp.es/regular/ y https://www.tilp.es/cogerlaguagua/): líneas 300/301 Santa Cruz–Los Llanos, 500 aeropuerto, 27/29 Puerto de Tazacorte, 110 Puntagorda, etc. La línea/sentido por parada solo se rellena si OSM lo trae; en la selección consultada no venía documentado, así que consta «sin documentar».
- Selección con reparto geográfico (greedy de máxima separación con sesgo al oeste/Time) para cubrir costa, montaña y los 14 municipios.

## Limitaciones honestas

- Coordenada = nodo OSM o centroide del polígono (`out center`); no es la entrada accesible. `lat_acceso/lon_acceso` quedan vacíos hasta verificarlos sobre ortofoto/capturas; no se inventan.
- No se calculó distancia exacta a la red vial para cada punto; la confianza es alta en nodos puntuales (paradas), media en centroides y propuestas, baja en propuestas de estación.
- Existencia y nombre según OSM a 2026-12-31; un negocio puede haber cerrado o cambiado sin que OSM lo refleje. Verificar en campo/ortofoto antes de modelar cada sitio como «calcado».
- GRAFCAN/IDECanarias, IGN/CartoCiudad, AENA y Puertos no se consultaron de forma sistemática en esta pasada; puerto/aeropuerto salen de OSM y quedan pendientes de contraste oficial.

## Tabla completa por categoría


### Paradas de guagua (30)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| PAR-001 | Iglesia Las Angustias | Los Llanos de Aridane | 28.661725 | -17.934534 | REAL | alta | alta |
| PAR-002 | El Faro | Fuencaliente de La Palma | 28.45568 | -17.84294 | REAL | alta | media |
| PAR-003 | Cruce La Fajana A | Barlovento | 28.830051 | -17.786688 | REAL | alta | media |
| PAR-004 | Aeropuerto | Villa de Mazo | 28.6218 | -17.752418 | REAL | alta | media |
| PAR-005 | Bajada Callejoncitos | Garafía | 28.814986 | -17.962111 | REAL | alta | alta |
| PAR-006 | El Remo | Los Llanos de Aridane | 28.553556 | -17.889205 | REAL | alta | alta |
| PAR-007 | Santa Lucía 1A | Puntallana | 28.728576 | -17.74709 | REAL | alta | media |
| PAR-008 | Casa Forestal A | Tijarafe | 28.736761 | -17.966654 | REAL | alta | alta |
| PAR-009 | Casa Zapata 1 B | Villa de Mazo | 28.551761 | -17.798756 | REAL | alta | media |
| PAR-010 | Cruz Del Castillo | Garafía | 28.802563 | -17.871614 | REAL | alta | media |
| PAR-011 | Refugio del Pilar | El Paso | 28.64465 | -17.832439 | REAL | alta | alta |
| PAR-012 | Mariposa | Los Llanos de Aridane | 28.607894 | -17.907028 | REAL | alta | alta |
| PAR-013 | Valle de La Luna | Breña Alta | 28.67814 | -17.776858 | REAL | alta | media |
| PAR-014 | Correos Los Galguitos A | San Andrés y Sauces | 28.780455 | -17.764037 | REAL | alta | media |
| PAR-015 | Centro de Visitantes del Roque de los Muchachos | Garafía | 28.766268 | -17.899718 | REAL | alta | alta |
| PAR-016 | Hotel Princess | Fuencaliente de La Palma | 28.502325 | -17.873441 | REAL | alta | media |
| PAR-017 | Hermosilla Alto A | El Paso | 28.653143 | -17.885915 | REAL | alta | alta |
| PAR-018 | Rotonda El Fayal | Puntagorda | 28.776808 | -17.97576 | REAL | alta | alta |
| PAR-019 | Plaza El Jesús | Tijarafe | 28.701241 | -17.95099 | REAL | alta | alta |
| PAR-020 | San Antonio B | Garafía | 28.808307 | -17.913844 | REAL | alta | alta |
| PAR-021 | Pino de la Virgen | Fuencaliente de La Palma | 28.509588 | -17.825759 | REAL | alta | media |
| PAR-022 | Briesta | Garafía | 28.781355 | -17.934832 | REAL | alta | alta |
| PAR-023 | Jedey B | Los Llanos de Aridane | 28.585367 | -17.880541 | REAL | alta | alta |
| PAR-024 | Casa Hermógenes | Villa de Mazo | 28.589303 | -17.781984 | REAL | alta | media |
| PAR-025 | Campo Futbol | Tazacorte | 28.631974 | -17.929953 | REAL | alta | alta |
| PAR-026 | La Cancela | Barlovento | 28.829058 | -17.838248 | REAL | alta | media |
| PAR-027 | La Palmera | Breña Alta | 28.639823 | -17.789753 | REAL | alta | media |
| PAR-028 | Los Tilos | San Andrés y Sauces | 28.790027 | -17.801071 | REAL | alta | media |
| PAR-029 | Cruz Chica B | Los Llanos de Aridane | 28.632656 | -17.903809 | REAL | alta | alta |
| PAR-030 | Playa Las Monjas | Los Llanos de Aridane | 28.576616 | -17.904423 | REAL | alta | alta |

### Estaciones de guaguas (5)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| EST-001 | Estación de Guaguas de Los Llanos | Los Llanos de Aridane | 28.660613 | -17.915951 | REAL | media | alta |
| EST-002 | Hospital | Breña Alta | 28.674208 | -17.790332 | REAL | media | media |
| EST-003 | Estación de guaguas propuesta — Santa Cruz de La Palma | Santa Cruz de La Palma | 28.68189 | -17.766335 | PROPUESTA | baja | media |
| EST-004 | Estación de guaguas propuesta — El Paso | El Paso | 28.651404 | -17.879915 | PROPUESTA | baja | alta |
| EST-005 | Estación de guaguas propuesta — Puntagorda | Puntagorda | 28.770893 | -17.97986 | PROPUESTA | baja | alta |

### Paradas de taxi (15)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| TAX-001 | Parada de taxi sin nombre en OSM (Tijarafe) | Tijarafe | 28.663876 | -17.942544 | REAL | alta | alta |
| TAX-002 | Parada de taxi sin nombre en OSM (Fuencaliente de La Palma) | Fuencaliente de La Palma | 28.493944 | -17.843306 | REAL | alta | media |
| TAX-003 | Parada de taxi sin nombre en OSM (Barlovento) | Barlovento | 28.829009 | -17.838199 | REAL | alta | media |
| TAX-004 | Parada de taxi sin nombre en OSM (Breña Baja) | Breña Baja | 28.648753 | -17.758522 | REAL | alta | media |
| TAX-005 | Aceshuttle | Los Llanos de Aridane | 28.586689 | -17.909806 | REAL | alta | alta |
| TAX-006 | Parada de taxi sin nombre en OSM (El Paso) | El Paso | 28.697451 | -17.85686 | REAL | alta | alta |
| TAX-007 | Refugio El Pilar | El Paso | 28.614151 | -17.836494 | REAL | alta | alta |
| TAX-008 | Parada de taxi sin nombre en OSM (El Paso) | El Paso | 28.651523 | -17.881108 | REAL | media | alta |
| TAX-009 | Shuttle Brecitos | El Paso | 28.685192 | -17.910127 | REAL | alta | alta |
| TAX-010 | Parada de taxi sin nombre en OSM (Villa de Mazo) | Villa de Mazo | 28.607063 | -17.78003 | REAL | alta | media |
| TAX-011 | Parada de taxi sin nombre en OSM (Santa Cruz de La Palma) | Santa Cruz de La Palma | 28.687835 | -17.761365 | REAL | alta | media |
| TAX-012 | Parada de taxi sin nombre en OSM (Los Llanos de Aridane) | Los Llanos de Aridane | 28.65917 | -17.913945 | REAL | alta | alta |
| TAX-013 | Parada de taxi sin nombre en OSM (El Paso) | El Paso | 28.654572 | -17.853126 | REAL | alta | alta |
| TAX-014 | Parada de taxi sin nombre en OSM (Tazacorte) | Tazacorte | 28.651034 | -17.945195 | REAL | alta | alta |
| TAX-015 | Parada de taxi sin nombre en OSM (Los Llanos de Aridane) | Los Llanos de Aridane | 28.587509 | -17.909833 | REAL | media | alta |

### Aparcamientos públicos (10)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| APA-001 | El Time | Tijarafe | 28.664655 | -17.942547 | REAL | media | alta |
| APA-002 | Faro de Fuencaliente | Fuencaliente de La Palma | 28.455457 | -17.843232 | REAL | media | media |
| APA-003 | El Charco | San Andrés y Sauces | 28.807197 | -17.76206 | REAL | media | media |
| APA-004 | hjg | Breña Baja | 28.634261 | -17.770875 | REAL | media | media |
| APA-005 | La Zarza | Garafía | 28.805706 | -17.907299 | REAL | media | alta |
| APA-006 | Mirador de la Cumbrecita | El Paso | 28.69789 | -17.856546 | REAL | media | alta |
| APA-007 | Roque de los Muchachos | Garafía | 28.754587 | -17.88515 | REAL | media | alta |
| APA-008 | HiperDino | El Paso | 28.651014 | -17.881463 | REAL | media | alta |
| APA-009 | Puerto | Santa Cruz de La Palma | 28.680302 | -17.767088 | REAL | media | media |
| APA-010 | Caldera de Taburiente | El Paso | 28.685748 | -17.909499 | REAL | media | alta |

### Garajes del jugador (8)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| GAR-001 | Garaje del jugador propuesto — Los Llanos de Aridane | Los Llanos de Aridane | 28.661542 | -17.933197 | PROPUESTA | media | alta |
| GAR-002 | Garaje del jugador propuesto — Barlovento | Barlovento | 28.83964 | -17.78241 | PROPUESTA | media | media |
| GAR-003 | Garaje del jugador propuesto — Fuencaliente de La Palma | Fuencaliente de La Palma | 28.460638 | -17.850468 | PROPUESTA | media | media |
| GAR-004 | Garaje del jugador propuesto — Garafía | Garafía | 28.82575 | -17.964538 | PROPUESTA | media | alta |
| GAR-005 | Garaje del jugador propuesto — Villa de Mazo | Villa de Mazo | 28.617881 | -17.753363 | PROPUESTA | media | media |
| GAR-006 | Garaje del jugador propuesto — Santa Cruz de La Palma | Santa Cruz de La Palma | 28.732701 | -17.828951 | PROPUESTA | media | media |
| GAR-007 | Garaje del jugador propuesto — Los Llanos de Aridane | Los Llanos de Aridane | 28.557154 | -17.893246 | PROPUESTA | media | alta |
| GAR-008 | Garaje del jugador propuesto — Tijarafe | Tijarafe | 28.739886 | -17.989878 | PROPUESTA | media | alta |

### Talleres de reparación y personalización (6)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| TAL-001 | Taller Lolo | Los Llanos de Aridane | 28.65372 | -17.917534 | REAL | alta | alta |
| TAL-002 | Hyundai | San Andrés y Sauces | 28.81121 | -17.773076 | REAL | alta | media |
| TAL-003 | Taller Felgar | Fuencaliente de La Palma | 28.496604 | -17.860108 | REAL | alta | media |
| TAL-004 | Taller TodometalDG | Breña Baja | 28.662555 | -17.764789 | REAL | alta | media |
| TAL-005 | Atlantico | El Paso | 28.650337 | -17.881105 | REAL | alta | alta |
| TAL-006 | Talleres Garnier | Santa Cruz de La Palma | 28.700711 | -17.760032 | REAL | alta | media |

### Concesionarios (4)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| CON-001 | Toyomotor | Los Llanos de Aridane | 28.652903 | -17.916289 | REAL | media | alta |
| CON-002 | Ángel Motor | Santa Cruz de La Palma | 28.686975 | -17.759993 | REAL | alta | media |
| CON-003 | Toyoservicio | Breña Alta | 28.673686 | -17.787932 | REAL | media | media |
| CON-004 | La Palma Wagen | Breña Baja | 28.661956 | -17.764175 | REAL | alta | media |

### Miradores (10)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| MIR-001 | Mirador El Time | Tijarafe | 28.663519 | -17.942348 | REAL | alta | alta |
| MIR-002 | Mirador de la Punta de Fuencaliente | Fuencaliente de La Palma | 28.453054 | -17.841018 | REAL | alta | media |
| MIR-003 | Puerto de Talavera | Barlovento | 28.830976 | -17.773873 | REAL | alta | media |
| MIR-004 | Mirador El Serradero | Garafía | 28.82576 | -17.964392 | REAL | alta | alta |
| MIR-005 | Mirador del Aeropuerto | Villa de Mazo | 28.617832 | -17.758966 | REAL | media | media |
| MIR-006 | Mirador Espigón del Roque | El Paso | 28.751603 | -17.881657 | REAL | alta | alta |
| MIR-007 | Mirador Literario Günter Grass | Puntallana | 28.741283 | -17.744732 | REAL | alta | media |
| MIR-008 | Mirador Volcan de Martin | Villa de Mazo | 28.541444 | -17.839189 | REAL | alta | media |
| MIR-009 | Mirrador de Puerto Naos | Los Llanos de Aridane | 28.591931 | -17.91057 | REAL | alta | alta |
| MIR-010 | Mirador Barranco de Garome | Tijarafe | 28.747131 | -17.967696 | REAL | alta | alta |

### Lugares turísticos (8)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| TUR-001 | Museo del Mojo | Tazacorte | 28.642898 | -17.934545 | REAL | alta | alta |
| TUR-002 | Mirador Literario Sanmao y José María | Barlovento | 28.842959 | -17.789181 | REAL | media | media |
| TUR-003 | Fuente Santa | Fuencaliente de La Palma | 28.459834 | -17.850662 | REAL | alta | media |
| TUR-004 | Museo de Interpretación del Gofio (MIGO) | Garafía | 28.789208 | -17.976241 | REAL | media | alta |
| TUR-005 | Museo Insular de Bellas Artes, Ciencias Naturales y Etnografía | Santa Cruz de La Palma | 28.68726 | -17.762232 | REAL | alta | media |
| TUR-006 | Parque Arqueologico de Belmaco | Villa de Mazo | 28.578042 | -17.776873 | REAL | alta | media |
| TUR-007 | Petroglifos | El Paso | 28.727229 | -17.883753 | REAL | alta | alta |
| TUR-008 | Los Baños del Charco Verde | Los Llanos de Aridane | 28.57324 | -17.898179 | REAL | alta | alta |

### Almacenes y centros de reparto (10)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| ALM-001 | El Nuevo Almacén | Los Llanos de Aridane | 28.652944 | -17.915922 | REAL | alta | alta |
| ALM-002 | Correos | Barlovento | 28.828123 | -17.804054 | REAL | alta | media |
| ALM-003 | Palmaplast | Santa Cruz de La Palma | 28.690203 | -17.760407 | REAL | alta | media |
| ALM-004 | Oficina de Correos | Garafía | 28.830185 | -17.944957 | REAL | alta | alta |
| ALM-005 | Post | Tijarafe | 28.711233 | -17.955862 | REAL | alta | alta |
| ALM-006 | Ivega | Breña Baja | 28.646378 | -17.769896 | REAL | media | media |
| ALM-007 | Parque empresarial | El Paso | 28.646811 | -17.877212 | REAL | media | alta |
| ALM-008 | Zona Industrial Buenavista | Breña Alta | 28.674171 | -17.788802 | REAL | media | media |
| ALM-009 | Oficina de Correos | Tazacorte | 28.640607 | -17.933062 | REAL | alta | alta |
| ALM-010 | Oficina de Correos | Los Llanos de Aridane | 28.658918 | -17.913519 | REAL | alta | alta |

### Fincas y empaquetadoras de plátanos (8)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| FIN-001 | Cupalma B | Los Llanos de Aridane | 28.655055 | -17.927715 | REAL | alta | alta |
| FIN-002 | Europlátano | San Andrés y Sauces | 28.800899 | -17.772863 | REAL | alta | media |
| FIN-003 | Almacén Cupalma 2 B | Fuencaliente de La Palma | 28.496047 | -17.870459 | REAL | alta | media |
| FIN-004 | Cooperativa Cupalma | Breña Baja | 28.662818 | -17.765381 | REAL | media | media |
| FIN-005 | Eco Finca Platano Lógico | Los Llanos de Aridane | 28.584819 | -17.907028 | REAL | media | alta |
| FIN-006 | Cooperativa Volcán de San Juan | Los Llanos de Aridane | 28.631963 | -17.912721 | REAL | media | alta |
| FIN-007 | Cooperativa La Prosperidad | Tijarafe | 28.673942 | -17.944085 | REAL | media | alta |
| FIN-008 | Finca Amado 2 | Breña Baja | 28.635899 | -17.778433 | REAL | alta | media |

### Centros de servicios públicos (5)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| SER-001 | Policia Local | Tazacorte | 28.65151 | -17.945227 | REAL | alta | alta |
| SER-002 | Policia Local | Barlovento | 28.829871 | -17.802762 | REAL | alta | media |
| SER-003 | Ayuntamiento de Fuencaliente de La Palma | Fuencaliente de La Palma | 28.494776 | -17.845204 | REAL | alta | media |
| SER-004 | Policía Local | Santa Cruz de La Palma | 28.677604 | -17.77019 | REAL | alta | media |
| SER-005 | Ayuntamiento de la Villa de Garafia | Garafía | 28.829881 | -17.945139 | REAL | alta | alta |

### Puntos de traslado de puerto y aeropuerto (5)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| PUE-001 | Puerto de Tazacorte | Tazacorte | 28.65165 | -17.945968 | REAL | alta | alta |
| PUE-002 | Aeropuerto de La Palma | Villa de Mazo | 28.626688 | -17.755235 | REAL | media | media |
| PUE-003 | Muelle de Santa Cruz de La Palma | Santa Cruz de La Palma | 28.67713 | -17.765566 | REAL | media | media |
| PUE-004 | Marina La Palma | Santa Cruz de La Palma | 28.679304 | -17.766916 | REAL | media | media |
| PUE-005 | Puerto de Santa Cruz de La Palma | Santa Cruz de La Palma | 28.675914 | -17.767011 | REAL | media | media |

### Puntos de competición (6)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| COM-001 | Competición propuesta — salida Miradores de La Cabezadas | Tijarafe | 28.674225 | -17.936824 | PROPUESTA | media | alta |
| COM-002 | Competición propuesta — salida Mirador de La Montañeta | Barlovento | 28.838495 | -17.78631 | PROPUESTA | media | media |
| COM-003 | Competición propuesta — salida Mirador Volcán de San Antonio | Fuencaliente de La Palma | 28.482881 | -17.851463 | PROPUESTA | media | media |
| COM-004 | Competición propuesta — salida Mirador del Aeropuerto | Breña Baja | 28.638524 | -17.75814 | PROPUESTA | media | media |
| COM-005 | Competición propuesta — salida Mirador de la paz | Garafía | 28.822572 | -17.947735 | PROPUESTA | media | alta |
| COM-006 | Competición propuesta — salida Puntallana | Puntallana | 28.737967 | -17.746558 | PROPUESTA | media | media |

### Desafíos de conducción (8)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| DES-001 | Desafío propuesto — Miradores de Las Cabezadas | Tijarafe | 28.674521 | -17.936715 | PROPUESTA | media | alta |
| DES-002 | Desafío propuesto — Mirador Astronómico Volcán de San Antonio | Fuencaliente de La Palma | 28.486308 | -17.848338 | PROPUESTA | media | media |
| DES-003 | Desafío propuesto — Puerto Espíndola | San Andrés y Sauces | 28.809633 | -17.763317 | PROPUESTA | media | media |
| DES-004 | Desafío propuesto — Mirador el Chorro | Garafía | 28.830998 | -17.944161 | PROPUESTA | media | alta |
| DES-005 | Desafío propuesto — Mirador de Risco Alto | Breña Baja | 28.643842 | -17.760459 | PROPUESTA | media | media |
| DES-006 | Desafío propuesto — Mirador del Roque Los Muchachos | Garafía | 28.754735 | -17.885319 | PROPUESTA | media | alta |
| DES-007 | Desafío propuesto — Mirador de Duraznero | Villa de Mazo | 28.579175 | -17.837433 | PROPUESTA | media | media |
| DES-008 | Desafío propuesto — Mirador de la Gracias | Puntagorda | 28.755627 | -17.975789 | PROPUESTA | media | alta |

### Bases de asistencia y grúas (4)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| GRU-001 | Base de asistencia propuesta — Disa | Los Llanos de Aridane | 28.658797 | -17.916386 | PROPUESTA | media | alta |
| GRU-002 | Base de asistencia propuesta — Estación de Servicio Shell Barlovento | Barlovento | 28.831701 | -17.80337 | PROPUESTA | media | media |
| GRU-003 | Base de asistencia propuesta — PCAN | Fuencaliente de La Palma | 28.50104 | -17.835078 | PROPUESTA | media | media |
| GRU-004 | Base de asistencia propuesta — Disa | Villa de Mazo | 28.619068 | -17.752695 | PROPUESTA | media | media |

### Hoteles y alojamientos (8)

| ID | Nombre | Municipio | Lat | Lon | Tipo | Confianza | Prioridad |
|---|---|---|---:|---:|---|---|---|
| HOT-001 | Valle Aridane | Los Llanos de Aridane | 28.658259 | -17.916101 | REAL | alta | alta |
| HOT-002 | La Palma Romántica Hotel | Barlovento | 28.822137 | -17.805332 | REAL | alta | media |
| HOT-003 | Villa los Torres II | Fuencaliente de La Palma | 28.498729 | -17.82553 | REAL | alta | media |
| HOT-004 | Aparthotel Castillete | Santa Cruz de La Palma | 28.687449 | -17.759878 | REAL | alta | media |
| HOT-005 | Meliá La Palma | Los Llanos de Aridane | 28.582364 | -17.909121 | REAL | media | alta |
| HOT-006 | Apartments Hotel Los Molinos | Breña Baja | 28.635342 | -17.774792 | REAL | media | media |
| HOT-007 | La Palma & Teneguía Princess | Fuencaliente de La Palma | 28.502816 | -17.873409 | REAL | alta | media |
| HOT-008 | La Flamenca | Tijarafe | 28.659158 | -17.951812 | REAL | media | alta |
