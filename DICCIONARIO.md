# Diccionario de columnas

P es potencia activa y Q es potencia reactiva. Una celda vacía significa que la fuente no trae el dato.

## `red/barras.csv`

Barras eléctricas de 0,27 a 500 kV, con su subestación y su voltaje en tres horas.

| Columna | Unidad | Significado |
|---|---|---|
| `barra` |  | barra eléctrica |
| `kV_nominal` |  |  |
| `subestacion` |  |  |
| `zona_CENACE` |  |  |
| `pais` |  |  |
| `tipo` |  | clase de elemento |
| `V_P03_pu` | por unidad |  |
| `V_P12_pu` | por unidad |  |
| `V_P19_pu` | por unidad |  |

## `red/lineas.csv`

Líneas de 22 a 500 kV: extremos, km, R, X, B, corriente nominal, capacidad y estado.

| Columna | Unidad | Significado |
|---|---|---|
| `linea` |  | nombre de la línea en el modelo |
| `barra_desde` |  | extremo inicial |
| `barra_hasta` |  | extremo final |
| `kV` | kV | voltaje |
| `longitud_km` | km |  |
| `circuitos_en_paralelo` |  |  |
| `R1_ohm` | ohm |  |
| `X1_ohm` | ohm |  |
| `B1_uS` | microsiemens |  |
| `I_nominal_kA` | kA | corriente nominal |
| `capacidad_MVA` | MVA |  |
| `R0_ohm` | ohm |  |
| `X0_ohm` | ohm |  |
| `B0_uS` | microsiemens |  |
| `estado` |  | en servicio o fuera de servicio a las 19:00 |
| `internacional` |  | país con el que conecta; vacío si es nacional |

## `red/transformadores_2_devanados.csv`

Transformadores de dos devanados.

| Columna | Unidad | Significado |
|---|---|---|
| `transformador` |  |  |
| `barra_alta` |  |  |
| `barra_baja` |  |  |
| `kV_alta` |  |  |
| `kV_baja` |  |  |
| `S_nominal_MVA` | MVA |  |
| `en_paralelo` |  |  |
| `uk_pct` | % | voltaje de cortocircuito |
| `perdidas_cobre_kW` | kW |  |
| `toma` |  | posición del cambiador de tomas |
| `paso_toma_pct` | % |  |
| `estado` |  | en servicio o fuera de servicio a las 19:00 |

## `red/transformadores_3_devanados.csv`

Transformadores de tres devanados.

| Columna | Unidad | Significado |
|---|---|---|
| `transformador` |  |  |
| `barra_alta` |  |  |
| `barra_media` |  |  |
| `barra_baja` |  |  |
| `kV_alta` |  |  |
| `kV_media` |  |  |
| `kV_baja` |  |  |
| `S_alta_MVA` | MVA |  |
| `S_media_MVA` | MVA |  |
| `S_baja_MVA` | MVA |  |
| `uk_alta_media_pct` | % |  |
| `uk_media_baja_pct` | % |  |
| `uk_baja_alta_pct` | % |  |
| `pcu_alta_media_kW` | kW |  |
| `pcu_media_baja_kW` | kW |  |
| `pcu_baja_alta_kW` | kW |  |
| `estado` |  | en servicio o fuera de servicio a las 19:00 |

## `red/compensacion.csv`

Capacitores, reactores y SVC.

| Columna | Unidad | Significado |
|---|---|---|
| `equipo` |  |  |
| `clase` |  | medicion o total de la empresa o subestación |
| `barra` |  | barra eléctrica |
| `kV` | kV | voltaje |
| `Q_capacitivo_Mvar` | Mvar |  |
| `Q_reactivo_Mvar` | Mvar |  |
| `estado_P19` |  | en servicio o fuera de servicio a las 19:00 |

## `red/elementos_excluidos.csv`

Elementos del modelo que no son equipos reales del Ecuador y se quitaron.

| Columna | Unidad | Significado |
|---|---|---|
| `elemento` |  |  |
| `motivo` |  |  |

## `generacion/unidades.csv`

Unidades de generación conectadas a su barra, con inercia y despacho en tres horas.

| Columna | Unidad | Significado |
|---|---|---|
| `unidad` |  |  |
| `central` |  | central a la que pertenece |
| `tecnologia` |  |  |
| `barra` |  | barra eléctrica |
| `kV` | kV | voltaje |
| `P_nominal_MW` | MW |  |
| `P_maxima_MW` | MW |  |
| `S_nominal_MVA` | MVA |  |
| `H_inercia_s` | segundos | constante de inercia en base de la máquina |
| `estado_P19` |  | en servicio o fuera de servicio a las 19:00 |
| `despacho_P03_MW` | MW |  |
| `despacho_P12_MW` | MW |  |
| `despacho_P19_MW` | MW |  |

## `generacion/catalogo_hidroelectricas.csv`

Hidroeléctricas: potencia, turbina, factor de producción y niveles del embalse.

| Columna | Unidad | Significado |
|---|---|---|
| `Item` |  |  |
| `Nombre` |  |  |
| `Código_Epsr` |  |  |
| `Tipo` |  |  |
| `Potencia_Nominal` |  |  |
| `Factor_de_Planta` |  |  |
| `Número_Unidades` |  |  |
| `Potencia_Unitaria` |  |  |
| `Potencia_Minima` |  |  |
| `Tipo_Turbina` |  |  |
| `Factor_de_Produción` |  |  |
| `Ubicación` |  |  |
| `Nivel_Mínimo_Embalse` |  |  |
| `Nivel_Maxímo_Embalse` |  |  |

## `generacion/catalogo_termicas.csv`

Térmicas: combustible, potencia mínima y tiempos de arranque.

| Columna | Unidad | Significado |
|---|---|---|
| `Item` |  |  |
| `Central` |  |  |
| `Unidad` |  |  |
| `Código_Epsr` |  |  |
| `Tipo` |  |  |
| `Combustible` |  |  |
| `Potencia_Nominal` |  |  |
| `Número_Unidades` |  |  |
| `Potencia_Unitaria` |  |  |
| `Potencia_Minima` |  |  |
| `T_min_Apagado` |  |  |
| `T_min_encendido` |  |  |
| `T_max_encendido` |  |  |
| `Carga_Estable` |  |  |
| `Ubicación` |  |  |

## `generacion/catalogo_renovables.csv`

Eólicas, biomasa y biogás.

| Columna | Unidad | Significado |
|---|---|---|
| `Item` |  |  |
| `Nombre` |  |  |
| `Código_Epsr` |  |  |
| `Tipo` |  |  |
| `Potencia_Nominal` |  |  |
| `Número_Unidades` |  |  |
| `Potencia_Unitaria` |  |  |
| `Potencia_Minima` |  |  |
| `Ubicación` |  |  |

## `generacion/operacion_termicas.csv`

Rampas, tiempos mínimos y tasa de falla de las térmicas.

| Columna | Unidad | Significado |
|---|---|---|
| `central` |  | central a la que pertenece |
| `unidades` |  |  |
| `P_min_MW` | MW |  |
| `P_max_MW` | MW |  |
| `combustible` |  |  |
| `t_min_operacion_h` | horas |  |
| `t_min_fuera_h` | horas |  |
| `rampa_subida_MW_min` |  |  |
| `rampa_bajada_MW_min` |  |  |
| `FOR_pct` | % | tasa de salida forzada |

## `generacion/operacion_hidroelectricas.csv`

Caudal turbinable, factor de producción y tasa de falla.

| Columna | Unidad | Significado |
|---|---|---|
| `central` |  | central a la que pertenece |
| `unidades` |  |  |
| `P_min_MW` | MW |  |
| `P_max_MW` | MW |  |
| `tipo` |  | clase de elemento |
| `factor_produccion_MW_m3s` | m3/s |  |
| `caudal_turbinable_min_m3s` | m3/s |  |
| `caudal_turbinable_max_m3s` | m3/s |  |
| `FOR_pct` | % | tasa de salida forzada |

## `generacion/costo_variable_termicas_2026-07.csv`

Costo variable de producción declarado, julio de 2026.

| Columna | Unidad | Significado |
|---|---|---|
| `empresa` |  |  |
| `unidad` |  |  |
| `codigo` |  | código del sistema de CENACE |
| `combustible` |  |  |
| `rendimiento` |  | kWh por galón, o la unidad del combustible |
| `combustible_USD_kWh` | USD por kWh |  |
| `transporte_USD_kWh` | USD por kWh |  |
| `lubricantes_quimicos_USD_kWh` | USD por kWh |  |
| `agua_USD_kWh` | USD por kWh |  |
| `servicios_auxiliares_USD_kWh` | USD por kWh |  |
| `total_USD_kWh` | USD por kWh |  |
| `total_ctvUSD_kWh` | USD por kWh |  |
| `P_efectiva_MW` | MW |  |

## `generacion/costo_variable_hidro_2026-07.csv`

Costo variable de las hidroeléctricas, julio de 2026.

| Columna | Unidad | Significado |
|---|---|---|
| `empresa` |  |  |
| `central` |  | central a la que pertenece |
| `codigo` |  | código del sistema de CENACE |
| `tipo` |  | clase de elemento |
| `recurso` |  |  |
| `agua_turbinada_USD_kWh` | USD por kWh |  |
| `lubricantes_USD_kWh` | USD por kWh |  |
| `auxiliares_USD_kWh` | USD por kWh |  |
| `total_USD_kWh` | USD por kWh |  |
| `total_USD_MWh` | USD por MWh |  |

## `generacion/centrales_plan_maestro_2022.csv`

Lista oficial de centrales por provincia.

| Columna | Unidad | Significado |
|---|---|---|
| `operador` |  |  |
| `central` |  | central a la que pertenece |
| `provincia` |  |  |
| `sistema` |  |  |
| `tecnologia` |  |  |
| `subtecnologia` |  |  |
| `P_nominal_MW` | MW |  |
| `P_efectiva_MW` | MW |  |

## `generacion/centrales_operativas_2025.csv`

Centrales operativas durante 2025 y su potencia efectiva.

| Columna | Unidad | Significado |
|---|---|---|
| `empresa` |  |  |
| `tipo` |  | clase de elemento |
| `naturaleza_juridica` |  |  |
| `central` |  | central a la que pertenece |
| `P_efectiva_MW` | MW |  |

## `generacion/factor_de_planta_2025.csv`

Factor de planta promedio por central en 2025.

| Columna | Unidad | Significado |
|---|---|---|
| `central` |  | central a la que pertenece |
| `factor_de_planta_pct` | % |  |

## `demanda/demanda_horaria_nacional.csv`

Demanda nacional del 1 de diciembre de 2025 al 18 de julio de 2026.

| Columna | Unidad | Significado |
|---|---|---|
| `fecha` |  | año, mes y día (o año y mes) |
| `hora` |  | fin del periodo; hay un registro adicional a las 19:30 |
| `demanda_MW` | MW |  |

## `demanda/cargas_por_barra.csv`

Cargas de la red en tres horas del 1 de abril de 2026.

| Columna | Unidad | Significado |
|---|---|---|
| `carga` |  |  |
| `barra` |  | barra eléctrica |
| `kV` | kV | voltaje |
| `P_P03_MW` | MW |  |
| `P_P12_MW` | MW |  |
| `P_P19_MW` | MW |  |
| `Q_P03_Mvar` | Mvar |  |
| `Q_P12_Mvar` | Mvar |  |
| `Q_P19_Mvar` | Mvar |  |

## `demanda/demanda_por_punto_semana.csv`

Siete días por empresa y punto de entrega.

| Columna | Unidad | Significado |
|---|---|---|
| `dia` |  | orden en el archivo; la fuente no trae fecha |
| `hora` |  | fin del periodo; hay un registro adicional a las 19:30 |
| `empresa` |  |  |
| `columna_original` |  | posición en el archivo original |
| `punto` |  |  |
| `clase` |  | medicion o total de la empresa o subestación |
| `MW` | MW |  |

## `demanda/demanda_por_punto_dia_tipico.csv`

Un día típico por empresa y punto de entrega.

| Columna | Unidad | Significado |
|---|---|---|
| `dia` |  | orden en el archivo; la fuente no trae fecha |
| `hora` |  | fin del periodo; hay un registro adicional a las 19:30 |
| `empresa` |  |  |
| `columna_original` |  | posición en el archivo original |
| `punto` |  |  |
| `clase` |  | medicion o total de la empresa o subestación |
| `MW` | MW |  |

## `demanda/demanda_mensual_2024_2025.csv`

Energía y potencia máxima mensual.

| Columna | Unidad | Significado |
|---|---|---|
| `mes` |  |  |
| `energia_2024_GWh` | GWh |  |
| `energia_2025_GWh` | GWh |  |
| `potencia_max_2024_MW` | MW |  |
| `potencia_max_2025_MW` | MW |  |

## `demanda/demanda_maxima_por_empresa_2024_2025.csv`

Potencia máxima anual por empresa distribuidora.

| Columna | Unidad | Significado |
|---|---|---|
| `empresa` |  |  |
| `P_max_2024_MW` | MW |  |
| `P_max_2025_MW` | MW |  |

## `hidrologia/embalses_diario_2020_2026.csv`

Nivel y caudal diario de ocho sitios, hasta el 19 de julio de 2026.

| Columna | Unidad | Significado |
|---|---|---|
| `fecha` |  | año, mes y día (o año y mes) |
| `Amaluza_nivel_msnm` | metros sobre el nivel del mar |  |
| `Amaluza_caudal_m3s` | m3/s |  |
| `Amaluza_caudal_lateral_m3s` | m3/s |  |
| `Mazar_nivel_msnm` | metros sobre el nivel del mar |  |
| `Mazar_caudal_m3s` | m3/s |  |
| `Mazar_Paute_caudal_total_m3s` | m3/s |  |
| `CocaCodo_nivel_msnm` | metros sobre el nivel del mar |  |
| `CocaCodo_caudal_m3s` | m3/s |  |
| `MarcelLaniado_nivel_msnm` | metros sobre el nivel del mar |  |
| `MarcelLaniado_caudal_m3s` | m3/s |  |
| `Pisayambo_nivel_msnm` | metros sobre el nivel del mar |  |
| `Pisayambo_caudal_m3s` | m3/s |  |
| `Delsitanisagua_nivel_msnm` | metros sobre el nivel del mar |  |
| `Delsitanisagua_caudal_m3s` | m3/s |  |
| `MinasSanFrancisco_nivel_msnm` | metros sobre el nivel del mar |  |
| `MinasSanFrancisco_caudal_m3s` | m3/s |  |

## `hidrologia/caudales_mensuales_1950_2023.csv`

Caudal mensual de 56 estaciones, de enero de 1950 a abril de 2023.

| Columna | Unidad | Significado |
|---|---|---|
| `fecha` |  | año, mes y día (o año y mes) |
| `Paute` |  |  |
| `Agoyan` |  |  |
| `Pucara` |  |  |
| `Hidronacion` |  |  |
| `Sibimbe` |  |  |
| `Mazar` |  |  |
| `Ocaña` |  |  |
| `Baba` |  |  |
| `Abanico` |  |  |
| `Calope` |  |  |
| `Topo` |  |  |
| `Chorillos` |  |  |
| `Apaqui` |  |  |
| `Sabnilla` |  |  |
| `Coca Codo` |  |  |
| `Jubones` |  |  |
| `La union` |  |  |
| `SJ Tambo` |  |  |
| `Quijos` |  |  |
| `Cardenillo` |  |  |
| `Delsitanisagua` |  |  |
| `Pilaton` |  |  |
| `Toachi` |  |  |
| `Victoria` |  |  |
| `Alazan` |  |  |
| `San Antonio` |  |  |
| `Manduriacu` |  |  |
| `Chirapi Chintal` |  |  |
| `Dudas` |  |  |
| `Tortugo` |  |  |
| `Chespi` |  |  |
| `San Bartolo` |  |  |
| `Soldados` |  |  |
| `Yanuncay` |  |  |
| `Minas Soldad` |  |  |
| `Jondachi` |  |  |
| `Santa Cruz` |  |  |
| `Due` |  |  |
| `Tigre` |  |  |
| `Verde Chico` |  |  |
| `Palmira` |  |  |
| `Sigchos` |  |  |
| `Pilalo 3` |  |  |
| `Normandia` |  |  |
| `Pusuno` |  |  |
| `Parambas` |  |  |
| `Maravilla` |  |  |
| `Magdalena` |  |  |
| `El Salto` |  |  |
| `Ibarra Ipaquí` |  |  |
| `San Jose Minas` |  |  |
| `Perlabi` |  |  |
| `Chalpi Grand` |  |  |
| `Vindobona` |  |  |
| `El Salado` |  |  |
| `Ulba` |  |  |

## `hidrologia/estaciones.csv`

Código y nombre de cada estación, con meses de dato.

| Columna | Unidad | Significado |
|---|---|---|
| `codigo` |  | código del sistema de CENACE |
| `estacion` |  |  |
| `coincidencia_pct` | % | meses en que coinciden el archivo por código y el archivo con nombre |
| `meses_comparados` |  |  |
| `meses_con_dato` |  |  |
| `caudal_medio_m3s` | m3/s |  |

## `operacion/flujos_por_elemento.csv`

Flujo AC de cada línea y transformador en tres horas.

| Columna | Unidad | Significado |
|---|---|---|
| `caso` |  | P03, P12 o P19 |
| `tipo` |  | clase de elemento |
| `elemento` |  |  |
| `P_desde_MW` | MW |  |
| `Q_desde_Mvar` | Mvar |  |
| `P_hasta_MW` | MW |  |
| `Q_hasta_Mvar` | Mvar |  |
| `P_terciario_MW` | MW |  |
| `Q_terciario_Mvar` | Mvar |  |
| `cargabilidad_pct` | % | carga respecto a la capacidad |

## `operacion/resumen_casos.csv`

Demanda, despacho y pérdidas de las tres horas.

| Columna | Unidad | Significado |
|---|---|---|
| `caso` |  | P03, P12 o P19 |
| `demanda_MW` | MW |  |
| `despacho_MW` | MW |  |
| `perdidas_MW` | MW |  |
| `fecha` |  | año, mes y día (o año y mes) |
| `hora` |  | fin del periodo; hay un registro adicional a las 19:30 |

## `referencias/datos_necesarios.csv`

Todo lo que necesita la base de datos para planificar: qué hay, qué se toma de afuera y qué falta.

| Columna | Unidad | Significado |
|---|---|---|
| `grupo` |  |  |
| `dato` |  |  |
| `prioridad` |  |  |
| `estado` |  | en el repositorio, parcial, referencia internacional o falta |
| `archivo` |  | dónde está el dato |
| `quien_lo_tiene_o_nota` |  |  |

## `referencias/costos_generacion.csv`

Inversión, O&M, consumo específico y factor de planta por tecnología.

| Columna | Unidad | Significado |
|---|---|---|
| `tecnologia` |  |  |
| `parametro` |  | qué se mide |
| `valor` | ver `unidad` | valor publicado |
| `unidad` |  |  |
| `dolares_del_anio` |  | año del dólar en que está el costo |
| `ambito` |  | país o región que representa |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/vida_util.csv`

Vida útil de centrales, líneas y subestaciones.

| Columna | Unidad | Significado |
|---|---|---|
| `elemento` |  |  |
| `vida_util_anios` | años |  |
| `ambito` |  | país o región que representa |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/costo_lineas_banco_mundial.csv`

Costo por km de líneas de 110 a 500 kV en proyectos del Banco Mundial.

| Columna | Unidad | Significado |
|---|---|---|
| `voltaje_kV` | kV |  |
| `circuitos` |  |  |
| `promedio_USD_por_km` | USD/km |  |
| `minimo_USD_por_km` | USD/km |  |
| `maximo_USD_por_km` | USD/km |  |
| `proyectos` |  | cuántos proyectos tiene la muestra |
| `dolares_del_anio` |  | año del dólar en que está el costo |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/costo_transmision_colombia.csv`

Líneas, bahías y transformadores de 230 y 500 kV según el regulador de Colombia.

| Columna | Unidad | Significado |
|---|---|---|
| `codigo` |  | unidad constructiva |
| `grupo` |  |  |
| `descripcion` |  |  |
| `voltaje_kV` | kV |  |
| `altitud` | m | nivel de altura sobre el mar |
| `configuracion` |  | sigla de la resolución |
| `valor_miles_COP_2008` | miles de pesos colombianos de 2008 |  |
| `por` |  | unidad a la que corresponde el valor |
| `vida_util_anios` | años |  |
| `fuente` |  | clave de `bibliografia.csv` |

## `referencias/precios_combustibles.csv`

Petróleo, gas, carbón y diésel, con proyección hasta 2028.

| Columna | Unidad | Significado |
|---|---|---|
| `combustible` |  |  |
| `periodo` |  | año, o año y mes |
| `valor` | ver `unidad` | valor publicado |
| `unidad` |  |  |
| `tipo` |  | observado o proyección |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/factores_emision_co2.csv`

CO2 por combustible.

| Columna | Unidad | Significado |
|---|---|---|
| `combustible` |  |  |
| `kg_CO2_por_MMBtu` | kg/MMBtu | poder calorífico superior |
| `MMBtu_por_unidad` | MMBtu | por la unidad indicada |
| `unidad` |  |  |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/tasa_de_descuento.csv`

Tasas usadas en la región y en proyectos de transmisión.

| Columna | Unidad | Significado |
|---|---|---|
| `caso` |  |  |
| `tasa_pct` | % |  |
| `ambito` |  | país o región que representa |
| `fuente` |  | clave de `bibliografia.csv` |
| `ubicacion_en_la_fuente` |  | tabla, figura o serie donde está el valor |
| `nota` |  |  |

## `referencias/fuentes_de_series.csv`

Dónde descargar viento, sol, coordenadas y precios de Colombia y Perú.

| Columna | Unidad | Significado |
|---|---|---|
| `dato` |  |  |
| `fuente` |  | cómo o quién lo publica |
| `que_entrega` |  |  |
| `resolucion` |  |  |
| `licencia` |  |  |
| `enlace` |  |  |
| `cuidado` |  | limitación de la fuente |

## `referencias/bibliografia.csv`

Autor, título, año y enlace de cada fuente.

| Columna | Unidad | Significado |
|---|---|---|
| `clave` |  | identificador que usan las otras tablas |
| `autor` |  |  |
| `titulo` |  |  |
| `anio` |  |  |
| `enlace` |  |  |
| `consultado` |  | fecha de consulta |
