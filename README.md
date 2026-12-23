# Sistema Nacional Interconectado del Ecuador: datos de la red existente

Red, generación, demanda e hidrología del SNI en tablas CSV, por elemento y sin reducir. La carpeta `datos` solo tiene datos registrados o exportados de su fuente. La carpeta `referencias` tiene, aparte, valores internacionales publicados para lo que falta en el Ecuador, cada uno con su cita. No hay supuestos propios ni resultados de optimización.

**Antes de hacerlo público, lee [AVISO.md](AVISO.md).** Parte de la información viene del convenio ESPE y CENACE.

![Mapa de la red existente del SNI, de 22 a 500 kV](imagenes/mapa_red_SNI.png)

Todas las líneas en servicio de 22 a 500 kV sobre el Ecuador continental. A la derecha se amplían Quito, Guayaquil y Cuenca, donde la red es más densa. Las líneas unen sus extremos en recta y no siguen su recorrido real. La posición de cada punto es aproximada o estimada, y su método está en [`ubicaciones_del_mapa.csv`](imagenes/ubicaciones_del_mapa.csv). Esas ubicaciones sirven para dibujar, no son un dato de CENACE.

Para ver los nombres de las subestaciones hay dos esquemas: [red completa](imagenes/red_completa_SNI.png) y [solo 230 y 500 kV](imagenes/red_230_500_kV.png).

## Cuántos nodos tiene

El sistema tiene **679 barras eléctricas** en Ecuador. La tabla `barras.csv` tiene 680 porque incluye Jamondino, el extremo colombiano de la interconexión.

| Voltaje | Barras |
|---|---:|
| 500 kV | 7 |
| 230 kV | 60 |
| 138 kV | 115 |
| 69 kV | 100 |
| De 22 a 46 kV | 105 |
| Menos de 22 kV (generadores y terciarios) | 292 |
| **Total** | **679** |

El modelo de PowerFactory tiene 4.809 secciones de barra. Aquí las que están unidas por interruptores cerrados cuentan como una sola barra.

## Qué tan completa está

- Están todos los elementos de la exportación del modelo de PowerFactory de CENACE. Solo se quitaron siete que no son equipos reales del Ecuador, listados en [`elementos_excluidos.csv`](datos/red/elementos_excluidos.csv).
- No es una red reducida ni equivalente.
- El modelo de CENACE llega hasta donde llega: no incluye los alimentadores de distribución y representa una fecha, el 1 de abril de 2026.
- La central y la tecnología de cada unidad se tomaron del libro de 39 barras, donde estaban clasificadas. Las unidades, sus potencias y sus barras son las de la exportación completa.

## La red en cifras

| Elemento | Cantidad |
|---|---:|
| Barras | 680 |
| Líneas | 353 |
| Transformadores de dos devanados | 229 |
| Transformadores de tres devanados | 125 |
| Equipos de compensación | 106 |
| Unidades de generación | 250 |
| Cargas | 272 |

| Voltaje | Líneas en Ecuador | km sumando cada circuito |
|---:|---:|---:|
| 500 kV | 8 | 612 |
| 230 kV | 93 | 5.224 |
| 138 kV | 135 | 3.440 |
| 69 kV | 60 | 710 |
| 46 kV | 47 | 220 |
| 22 kV | 5 | 16 |

## Cómo está organizado

```text
SNI-Ecuador
├── README.md                 presentación y advertencias
├── DICCIONARIO.md            significado y unidad de cada columna
├── FUENTES.md                origen de cada tabla
├── AVISO.md                  condiciones de uso
├── comprobar.py              revisa los datos (F5 en Spyder)
├── imagenes                  mapa y esquemas de la red
├── comparacion               cruce entre fuentes
├── referencias               valores internacionales con su cita, y lista de datos que faltan
└── datos
    ├── red                   barras, líneas, transformadores y compensación
    ├── generacion            unidades, catálogos, operación y costos
    ├── demanda               horaria, mensual, por barra y por punto de entrega
    ├── hidrologia            caudales y niveles de embalses
    └── operacion             flujos en tres horas
```

## Red de transmisión
| Archivo | Contenido | Filas | Fuente |
|---|---|---:|---|
| [`barras.csv`](datos/red/barras.csv) | Barras eléctricas de 0,27 a 500 kV, con su subestación y su voltaje en tres horas | 680 | PF |
| [`lineas.csv`](datos/red/lineas.csv) | Líneas de 22 a 500 kV: extremos, km, R, X, B, corriente nominal, capacidad y estado | 353 | PF, CAT |
| [`transformadores_2_devanados.csv`](datos/red/transformadores_2_devanados.csv) | Transformadores de dos devanados | 229 | PF |
| [`transformadores_3_devanados.csv`](datos/red/transformadores_3_devanados.csv) | Transformadores de tres devanados | 125 | PF |
| [`compensacion.csv`](datos/red/compensacion.csv) | Capacitores, reactores y SVC | 106 | PF |
| [`elementos_excluidos.csv`](datos/red/elementos_excluidos.csv) | Elementos del modelo que no son equipos reales del Ecuador y se quitaron | 7 | PF |

## Generación
| Archivo | Contenido | Filas | Fuente |
|---|---|---:|---|
| [`unidades.csv`](datos/generacion/unidades.csv) | Unidades de generación conectadas a su barra, con inercia y despacho en tres horas | 250 | PF, CAT |
| [`catalogo_hidroelectricas.csv`](datos/generacion/catalogo_hidroelectricas.csv) | Hidroeléctricas: potencia, turbina, factor de producción y niveles del embalse | 64 | CONV |
| [`catalogo_termicas.csv`](datos/generacion/catalogo_termicas.csv) | Térmicas: combustible, potencia mínima y tiempos de arranque | 120 | CONV |
| [`catalogo_renovables.csv`](datos/generacion/catalogo_renovables.csv) | Eólicas, biomasa y biogás | 8 | CONV |
| [`operacion_termicas.csv`](datos/generacion/operacion_termicas.csv) | Rampas, tiempos mínimos y tasa de falla de las térmicas | 108 | CAT |
| [`operacion_hidroelectricas.csv`](datos/generacion/operacion_hidroelectricas.csv) | Caudal turbinable, factor de producción y tasa de falla | 62 | CAT |
| [`costo_variable_termicas_2026-07.csv`](datos/generacion/costo_variable_termicas_2026-07.csv) | Costo variable de producción declarado, julio de 2026 | 151 | CONV |
| [`costo_variable_hidro_2026-07.csv`](datos/generacion/costo_variable_hidro_2026-07.csv) | Costo variable de las hidroeléctricas, julio de 2026 | 64 | CONV |
| [`centrales_plan_maestro_2022.csv`](datos/generacion/centrales_plan_maestro_2022.csv) | Lista oficial de centrales por provincia | 300 | PME |
| [`centrales_operativas_2025.csv`](datos/generacion/centrales_operativas_2025.csv) | Centrales operativas durante 2025 y su potencia efectiva | 198 | IA25 |
| [`factor_de_planta_2025.csv`](datos/generacion/factor_de_planta_2025.csv) | Factor de planta promedio por central en 2025 | 112 | IA25 |

## Demanda
| Archivo | Contenido | Filas | Fuente |
|---|---|---:|---|
| [`demanda_horaria_nacional.csv`](datos/demanda/demanda_horaria_nacional.csv) | Demanda nacional del 1 de diciembre de 2025 al 18 de julio de 2026 | 5.750 | CONV |
| [`cargas_por_barra.csv`](datos/demanda/cargas_por_barra.csv) | Cargas de la red en tres horas del 1 de abril de 2026 | 272 | PF |
| [`demanda_por_punto_semana.csv`](datos/demanda/demanda_por_punto_semana.csv) | Siete días por empresa y punto de entrega | 50.225 | CAT |
| [`demanda_por_punto_dia_tipico.csv`](datos/demanda/demanda_por_punto_dia_tipico.csv) | Un día típico por empresa y punto de entrega | 7.200 | CAT |
| [`demanda_mensual_2024_2025.csv`](datos/demanda/demanda_mensual_2024_2025.csv) | Energía y potencia máxima mensual | 12 | IA25 |
| [`demanda_maxima_por_empresa_2024_2025.csv`](datos/demanda/demanda_maxima_por_empresa_2024_2025.csv) | Potencia máxima anual por empresa distribuidora | 18 | IA25 |

## Hidrología
| Archivo | Contenido | Filas | Fuente |
|---|---|---:|---|
| [`embalses_diario_2020_2026.csv`](datos/hidrologia/embalses_diario_2020_2026.csv) | Nivel y caudal diario de ocho sitios, hasta el 19 de julio de 2026 | 2.391 | CONV |
| [`caudales_mensuales_1950_2023.csv`](datos/hidrologia/caudales_mensuales_1950_2023.csv) | Caudal mensual de 56 estaciones, de enero de 1950 a abril de 2023 | 880 | CAT |
| [`estaciones.csv`](datos/hidrologia/estaciones.csv) | Código y nombre de cada estación, con meses de dato | 56 | CAT |

## Operación
| Archivo | Contenido | Filas | Fuente |
|---|---|---:|---|
| [`flujos_por_elemento.csv`](datos/operacion/flujos_por_elemento.csv) | Flujo AC de cada línea y transformador en tres horas | 2.121 | PF |
| [`resumen_casos.csv`](datos/operacion/resumen_casos.csv) | Demanda, despacho y pérdidas de las tres horas | 3 | PF |

Los casos P03, P12 y P19 son las 03:00, 12:00 y 19:00 del 1 de abril de 2026, según el despacho programado de CENACE.

## Referencias internacionales

No son datos del SNI. Sirven para completar lo que no está disponible en el país. La explicación y las advertencias están en [`referencias/README.md`](referencias/README.md).

| Archivo | Contenido | Filas |
|---|---|---:|
| [`datos_necesarios.csv`](referencias/datos_necesarios.csv) | Todo lo que necesita la base de datos para planificar: qué hay, qué se toma de afuera y qué falta | 26 |
| [`costos_generacion.csv`](referencias/costos_generacion.csv) | Inversión, O&M, consumo específico y factor de planta por tecnología | 77 |
| [`vida_util.csv`](referencias/vida_util.csv) | Vida útil de centrales, líneas y subestaciones | 12 |
| [`costo_lineas_banco_mundial.csv`](referencias/costo_lineas_banco_mundial.csv) | Costo por km de líneas de 110 a 500 kV en proyectos del Banco Mundial | 10 |
| [`costo_transmision_colombia.csv`](referencias/costo_transmision_colombia.csv) | Líneas, bahías y transformadores de 230 y 500 kV según el regulador de Colombia | 35 |
| [`precios_combustibles.csv`](referencias/precios_combustibles.csv) | Petróleo, gas, carbón y diésel, con proyección hasta 2028 | 31 |
| [`factores_emision_co2.csv`](referencias/factores_emision_co2.csv) | CO2 por combustible | 9 |
| [`tasa_de_descuento.csv`](referencias/tasa_de_descuento.csv) | Tasas usadas en la región y en proyectos de transmisión | 4 |
| [`fuentes_de_series.csv`](referencias/fuentes_de_series.csv) | Dónde descargar viento, sol, coordenadas y precios de Colombia y Perú | 7 |
| [`bibliografia.csv`](referencias/bibliografia.csv) | Autor, título, año y enlace de cada fuente | 11 |

## Comparación entre fuentes

La carpeta [`comparacion`](comparacion) cruza las fuentes entre sí. El resumen está en [`comparacion/resumen.csv`](comparacion/resumen.csv).

| Prueba | Resultado |
|---|---|
| Balance de potencia en cada barra, tres horas | cierra con un error máximo de 0,0001 MW |
| Pico de diciembre de 2025: serie horaria contra Informe Anual | 5.059,94 MW en las dos |
| Caudales de enero a noviembre de 2025: serie diaria contra Informe Anual | diferencia máxima de 0,02 % en 66 comparaciones |
| Suma de empresas contra total nacional | coincide en los ocho días |
| Longitud de 500 kV contra Informe Anual | 611,7 y 610,2 km |
| Líneas comparadas con el catálogo anterior | 228; 43 con alguna diferencia mayor a 1 %, de ellas 13 de 138 kV o más |

Para repetir la revisión, abre `comprobar.py` en Spyder y presiona F5.

## Lo que hay que saber antes de usarlos

1. **Eólica y solar.** En `unidades.csv` su potencia es la que estaba disponible en la hora modelada (20 MW eólicos y 0,6 MW solares). No es la potencia instalada, que es de 71,8 y 23,6 MW según el Informe Anual 2025.
2. **Capacidad por fuente.** Cada fuente da un total distinto porque cambia la fecha y lo que cuenta. Ver [`capacidad_por_fuente.csv`](comparacion/capacidad_por_fuente.csv).
3. **Energía de diciembre de 2025.** La serie horaria suma 2.986,8 GWh y el Informe Anual dice 2.868,2 GWh. La diferencia de 4,1 % no está explicada.
4. **Kilómetros de 230 y 138 kV.** Aquí se suma cada circuito por separado. El Informe Anual da valores menores y no aclara cómo los cuenta.
5. **Días por punto de entrega.** La fuente no trae fechas. Los archivos originales de lunes, miércoles, sábado y domingo típicos contenían el mismo día, así que se publica una sola vez.
6. **Estación Ulba.** El Excel de caudales perdió la parte entera de los valores. Se usó el archivo original `hidrologia.dat`.
7. **Coordenadas.** Las fuentes de la red no las traen. Las del mapa son aproximadas o estimadas y están aparte, en `imagenes/ubicaciones_del_mapa.csv`.
8. **Barras separadas.** Un nombre que termina en `__2`, `__3` o similar es una sección o celda separada por un interruptor abierto a las 19:00.
9. **Secuencia cero.** R0, X0 y B0 solo están en las líneas que aparecen en el catálogo anterior.

El significado y la unidad de cada columna están en [DICCIONARIO.md](DICCIONARIO.md). El origen de cada tabla está en [FUENTES.md](FUENTES.md).

## Formato

CSV separado por comas, con punto decimal y codificación UTF-8. En Excel en español, ábrelos con Datos, Obtener datos, Desde texto o CSV.
