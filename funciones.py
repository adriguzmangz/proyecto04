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
