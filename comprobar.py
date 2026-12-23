# -*- coding: utf-8 -*-
"""
COMPRUEBA LOS DATOS DEL REPOSITORIO. Abrir en Spyder y presionar F5.
Solo lee los CSV de las carpetas datos/ y referencias/. No modifica nada y no usa ningún modelo de optimización.
"""
from pathlib import Path
import pandas as pd

D = Path(__file__).resolve().parent / "datos"
leer = lambda ruta: pd.read_csv(D / ruta)
fallas = []


def prueba(texto, ok):
    print(("PASA   " if ok else "FALLA  ") + texto)
    if not ok:
        fallas.append(texto)


barras, lineas = leer("red/barras.csv"), leer("red/lineas.csv")
t2, t3 = leer("red/transformadores_2_devanados.csv"), leer("red/transformadores_3_devanados.csv")
unidades, cargas = leer("generacion/unidades.csv"), leer("demanda/cargas_por_barra.csv")
flujos = leer("operacion/flujos_por_elemento.csv")
existe = set(barras.barra)

print("1. CONSISTENCIA DE LA RED")
prueba("no hay barras repetidas", not barras.barra.duplicated().any())
for nombre, t, clave, columnas in (("líneas", lineas, "linea", ["barra_desde", "barra_hasta"]),
                                   ("transformadores de 2 devanados", t2, "transformador", ["barra_alta", "barra_baja"]),
                                   ("transformadores de 3 devanados", t3, "transformador", ["barra_alta", "barra_media", "barra_baja"]),
                                   ("unidades", unidades, "unidad", ["barra"]), ("cargas", cargas, "carga", ["barra"])):
    prueba(f"{nombre}: sin repetidos", not t[clave].duplicated().any())
    en = t[t.internacional.isna()] if "internacional" in t else t      # las internacionales terminan fuera del país
    prueba(f"{nombre}: todas sus barras existen", all(set(en[c]) <= existe for c in columnas))
prueba("reactancia de todas las líneas mayor que cero", (lineas.X1_ohm > 0).all())
nacionales = lineas[lineas.internacional.isna()]
voltaje = barras.set_index("barra").kV_nominal
prueba("cada línea une barras de su mismo voltaje", all(
    (nacionales[c].map(voltaje) / nacionales.kV - 1).abs().max() < 0.05 for c in ("barra_desde", "barra_hasta")))

print("\n2. BALANCE DE POTENCIA EN CADA BARRA (generación = carga + lo que sale por la red)")
partes = (("linea", lineas.set_index("linea"), {"barra_desde": "P_desde_MW", "barra_hasta": "P_hasta_MW"}),
          ("transformador 2 devanados", t2.set_index("transformador"), {"barra_alta": "P_desde_MW", "barra_baja": "P_hasta_MW"}),
          ("transformador 3 devanados", t3.set_index("transformador"),
           {"barra_alta": "P_desde_MW", "barra_media": "P_hasta_MW", "barra_baja": "P_terciario_MW"}))
exterior = set(barras[barras.pais != "Ecuador"].barra)
for caso in ("P03", "P12", "P19"):
    f, trozos = flujos[flujos.caso == caso], []
    for tipo, tabla, extremos in partes:
        g = f[f.tipo == tipo]
        trozos += [pd.Series(g[p].values, index=g.elemento.map(tabla[b]).values).dropna() for b, p in extremos.items()]
    sale = pd.concat(trozos).groupby(level=0).sum()
    gen, car = unidades.groupby("barra")[f"despacho_{caso}_MW"].sum(), cargas.groupby("barra")[f"P_{caso}_MW"].sum()
    dif = gen.sub(car, fill_value=0).sub(sale, fill_value=0).drop(labels=list(exterior), errors="ignore").abs()
    prueba(f"{caso}: descuadre máximo {dif.max():.4f} MW en {len(dif)} barras", dif.max() < 0.01)

print("\n3. DEMANDA E HIDROLOGÍA")
h = leer("demanda/demanda_horaria_nacional.csv")
prueba("demanda horaria: 25 registros por día y sin vacíos", (h.groupby("fecha").size() == 25).all() and h.demanda_MW.notna().all())
m = leer("demanda/demanda_mensual_2024_2025.csv").set_index("mes")
pico = h[h.fecha.str.startswith("2025-12")].demanda_MW.max()
prueba(f"pico de diciembre de 2025: {pico:.2f} MW, igual al Informe Anual", abs(pico - m.potencia_max_2025_MW[12]) < 0.01)
for archivo in ("semana", "dia_tipico"):
    p = leer(f"demanda/demanda_por_punto_{archivo}.csv")
    total = p[p.punto == "TOTAL"].set_index(["dia", "hora"]).MW
    suma = p[p.punto.str.match(r"T\.\s?(E\.E|CNEL)")].groupby(["dia", "hora"]).MW.sum()
    prueba(f"demanda por punto ({archivo}): la suma de empresas da el total nacional", (suma - total).abs().max() < 0.1)
e = leer("hidrologia/embalses_diario_2020_2026.csv")
dias = pd.to_datetime(e.fecha)
prueba("embalses: sin días repetidos", not dias.duplicated().any())
faltan = pd.date_range(dias.min(), dias.max()).difference(dias)
print("       días sin dato:", ", ".join(d.strftime("%Y-%m-%d") for d in faltan) or "ninguno")
q = leer("hidrologia/caudales_mensuales_1950_2023.csv").set_index("fecha")
prueba("caudales mensuales: sin meses repetidos ni valores negativos", not q.index.duplicated().any() and not (q < 0).any().any())

print("\n4. REFERENCIAS INTERNACIONALES")
R = D.parent / "referencias"
claves = set(pd.read_csv(R / "bibliografia.csv").clave)
for archivo in ("costos_generacion", "vida_util", "costo_lineas_banco_mundial", "costo_transmision_colombia",
                "precios_combustibles", "factores_emision_co2", "tasa_de_descuento"):
    t = pd.read_csv(R / f"{archivo}.csv")
    prueba(f"{archivo}: cada fila tiene su fuente en la bibliografía", t.fuente.isin(claves).all())
n = pd.read_csv(R / "datos_necesarios.csv")
rutas = [x for celda in n.archivo.dropna() for x in celda.split(" y ")]
prueba("datos necesarios: los archivos indicados existen", all((D.parent / x).exists() for x in rutas))
print("       datos por estado:", ", ".join(f"{k}: {v}" for k, v in n.estado.value_counts().items()))

print("\nRESULTADO:", "todas las pruebas pasan." if not fallas else f"{len(fallas)} prueba(s) no pasan.")
