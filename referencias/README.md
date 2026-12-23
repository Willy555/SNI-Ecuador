# Referencias internacionales

Valores publicados por organismos internacionales para completar los datos que no existen o no están disponibles para el Ecuador. **No son datos del SNI.** Los datos reales del sistema están en la carpeta [`datos`](../datos).

Cada valor tiene su fuente, el lugar exacto donde está y el año. Los enlaces están en [`bibliografia.csv`](bibliografia.csv). Consultado el 22 de diciembre de 2026.

| Archivo | Contenido | Filas |
|---|---|---:|
| [`datos_necesarios.csv`](datos_necesarios.csv) | Todo lo que necesita la base de datos para planificar: qué hay, qué se toma de afuera y qué falta | 26 |
| [`costos_generacion.csv`](costos_generacion.csv) | Inversión, O&M, consumo específico y factor de planta por tecnología | 77 |
| [`vida_util.csv`](vida_util.csv) | Vida útil de centrales, líneas y subestaciones | 12 |
| [`costo_lineas_banco_mundial.csv`](costo_lineas_banco_mundial.csv) | Costo por km de líneas de 110 a 500 kV en proyectos del Banco Mundial | 10 |
| [`costo_transmision_colombia.csv`](costo_transmision_colombia.csv) | Líneas, bahías y transformadores de 230 y 500 kV según el regulador de Colombia | 35 |
| [`precios_combustibles.csv`](precios_combustibles.csv) | Petróleo, gas, carbón y diésel, con proyección hasta 2028 | 31 |
| [`factores_emision_co2.csv`](factores_emision_co2.csv) | CO2 por combustible | 9 |
| [`tasa_de_descuento.csv`](tasa_de_descuento.csv) | Tasas usadas en la región y en proyectos de transmisión | 4 |
| [`fuentes_de_series.csv`](fuentes_de_series.csv) | Dónde descargar viento, sol, coordenadas y precios de Colombia y Perú | 7 |
| [`bibliografia.csv`](bibliografia.csv) | Autor, título, año y enlace de cada fuente | 11 |

## Costos por tecnología

En dólares de 2025. IRENA es el promedio mundial y EIA es Estados Unidos.

| Tecnología | Inversión IRENA (USD/kW) | Inversión EIA (USD/kW) | O&M fijo EIA (USD/kW-año) |
|---|---:|---:|---:|
| Solar fotovoltaica | 667 | 1.484 | 23,60 |
| Eólica terrestre | 976 | 1.712 | 34,57 |
| Hidroeléctrica | 2.079 | 3.280 | 51,30 |
| Geotermia | 5.997 | 3.282 | 167,86 |
| Gas, ciclo combinado de varios ejes | no incluye | 1.032 | 12,69 |
| Batería de 4 horas | 560 (140 USD/kWh) | 1.521 | 41,84 |

## Qué falta y quién lo tiene

| Dato | Prioridad | Estado | Quién lo tiene o nota |
|---|---|---|---|
| Fechas de retiro de centrales | importante | falta | CELEC o Ministerio; la vida útil típica está en referencias/vida_util.csv |
| Demanda horaria de un año completo | indispensable | parcial | Cubre de diciembre de 2025 a julio de 2026; faltan agosto a noviembre. CENACE |
| Demanda horaria por barra | importante | parcial | Hay tres horas de un día. CENACE y distribuidoras |
| Proyección de demanda hasta 2050 por escenario | indispensable | falta | Ministerio, Plan Maestro de Electricidad |
| Volumen útil y curva cota-volumen de Mazar, Daule Peripa y Pisayambo | indispensable | falta | CELEC o CENACE. No tiene reemplazo internacional |
| Precio internacional de fuel oil | importante | falta | EIA, Short-Term Energy Outlook, tabla de precios de energía |
| MW, barra, fecha y costo de cada proyecto futuro | indispensable | falta | Ministerio y CELEC. No tiene reemplazo internacional |
| Potencial máximo por zona en MW | importante | falta | Ministerio; el de sol y viento se puede calcular con los atlas |
| Límite de intercambio con Colombia y Perú, normal y en sequía | importante | falta | CENACE |
| Costo de la energía no servida | importante | falta | Ministerio o estudio nacional. Depende de la economía del país |
| Reserva y metas de CO2 | importante | falta | Ministerio y CENACE |

## Cuidado al usarlos

1. **Año del dólar.** Los costos de generación están en dólares de 2025, los de líneas del Banco Mundial en dólares de 2010 y los de Colombia en miles de pesos colombianos de 2008. Hay que llevarlos a un mismo año y moneda antes de compararlos.
2. **Qué costo es.** IRENA da el costo total instalado. La EIA no incluye los intereses durante la construcción.
3. **Hidroeléctrica y geotermia de la EIA.** Es la planta más barata según el sitio en Estados Unidos, no un promedio.
4. **Combustibles.** De 2026 en adelante son proyecciones del Banco Mundial en dólares corrientes. No incluyen flete ni regasificación. El diésel subió de 2,222 USD/galón en 2025 a 4,208 en agosto de 2026.
5. **Factor de planta de IRENA.** Es mundial. Para Ecuador se usa el recurso de cada sitio.
6. **Configuración de subestaciones de Colombia.** Las siglas (BS, BPT, DB, DBT, DBB, IM, AN, EDB, EDBT) se dejaron como están en la resolución.
7. **Renewables.ninja.** Su licencia no permite uso comercial. Para un trabajo contratado hay que pedir permiso.
