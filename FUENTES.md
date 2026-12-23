# Fuentes

| Clave | Fuente | Acceso |
|---|---|---|
| PF | Modelo de PowerFactory de CENACE "Ecua_Col_Abril_01_Programado", 1 de abril de 2026, exportado sin cambios en los parámetros | convenio ESPE y CENACE |
| CONV | Archivos entregados en el convenio ESPE y CENACE: perfil de demanda 2026, caudales y embalses, costos variables de julio de 2026 y base de datos de centrales | convenio ESPE y CENACE |
| CAT | Carpeta "Información SNI Ecuador": catálogo de líneas, inercias, datos de generadores, series de caudales y demanda por punto de entrega | sin licencia indicada; por confirmar |
| IA25 | CENACE, Informe Anual 2025 | público |
| PME | Plan Maestro de Electricidad, capítulo 4, Anexo 1. Transcripción de [EcuadorElectricGrid](https://github.com/Mateo27007/EcuadorElectricGrid), licencia Apache 2.0 | público |

Las fuentes de la carpeta `referencias` son publicaciones internacionales. Su autor, título, año y enlace están en [`referencias/bibliografia.csv`](referencias/bibliografia.csv).

## Qué se hizo con los datos

- Las secciones de barra unidas por interruptores cerrados se juntaron en una sola barra eléctrica.
- Se quitaron los elementos ficticios y los equivalentes de otros países. Están en `datos/red/elementos_excluidos.csv`.
- La capacidad de cada línea es raíz de 3 por voltaje por corriente nominal.
- El valor -99 de las series de caudal es "sin dato" y aquí queda vacío.
- Los parámetros eléctricos no se ajustaron ni se completaron. Donde no hay dato, la celda está vacía.
