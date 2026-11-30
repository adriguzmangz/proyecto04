import csv
import os

MTU_DEFECTO = 1500
COLUMNAS = ("timestamp", "interfaz", "bytes_tx", "bytes_rx", "paquetes_descartados")
INCLUIR_RX_EN_TRAFICO = False
def leer_csv(ruta):
    if not ruta.lower().endswith(".csv"):
        raise ValueError("El archivo debe tener extensión .csv")
    if not os.path.isfile(ruta):
        raise FileNotFoundError("No se encontró el archivo seleccionado")

    datos = {}
    with open(ruta, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        faltantes = set(COLUMNAS) - set(lector.fieldnames or [])
        if faltantes:
            raise ValueError("Faltan columnas: " + ", ".join(sorted(faltantes)))

        for numero_fila, fila in enumerate(lector, start=2):
            try:
                registro = {
                    "timestamp": fila["timestamp"],
                    "bytes_tx": int(fila["bytes_tx"]),
                    "bytes_rx": int(fila["bytes_rx"]),
                    "paquetes_descartados": int(fila["paquetes_descartados"]),
                }
            except (TypeError, ValueError):
                raise ValueError(f"Valor no numérico en la fila {numero_fila}")
            datos.setdefault(fila["interfaz"], []).append(registro)

    if not datos:
        raise ValueError("El archivo no contiene registros")
    return datos
def bytes_a_mbps(bytes_por_minuto):
    return bytes_por_minuto * 8 / 60 / 1_000_000
def calcular_metricas(datos, mtu=MTU_DEFECTO):
    if mtu <= 0:
        raise ValueError("El MTU debe ser mayor que cero")

    metricas = {}
    for interfaz, registros in datos.items():
        if not registros:
            continue

        trafico_mbps = []
        bytes_totales = 0
        descartados = 0
        for r in registros:
            bytes_minuto = r["bytes_tx"] + (r["bytes_rx"] if INCLUIR_RX_EN_TRAFICO else 0)
            trafico_mbps.append(bytes_a_mbps(bytes_minuto))
            bytes_totales += r["bytes_tx"] + r["bytes_rx"]
            descartados += r["paquetes_descartados"]

        paquetes_totales = bytes_totales / mtu
        perdida = descartados / paquetes_totales * 100 if paquetes_totales else 0.0

        metricas[interfaz] = {
            "promedio_mbps": sum(trafico_mbps) / len(trafico_mbps),
            "pico_mbps": max(trafico_mbps),
            "perdida_pct": perdida,
        }
    return metricas


def estado_interfaz(promedio_mbps, umbral_pct, capacidad_mbps=100):
    umbral_mbps = umbral_pct * capacidad_mbps / 100
    if promedio_mbps > umbral_mbps:
        return "Congestionada"
    return "Normal"
def estado_general(estados):
    if "Congestionada" in estados:
        return "Congestionada"
    return "Normal"
def resumen_alertas(metricas, umbral_perdida, umbral_congestion, capacidad_mbps=100):
    congestionadas = 0
    con_perdidas = []
    for interfaz, m in metricas.items():
        estado = estado_interfaz(m["promedio_mbps"], umbral_congestion, capacidad_mbps)
        if estado == "Congestionada":
            congestionadas += 1
        if m["perdida_pct"] > umbral_perdida:
            con_perdidas.append(interfaz)

    if con_perdidas:
        mensaje = f"Se detectaron pérdidas en {len(con_perdidas)} interfaz(s)"
    else:
        mensaje = "Sin pérdidas detectadas"

    return {"congestionadas": congestionadas, "con_perdidas": con_perdidas, "mensaje": mensaje}
