"""
analisis.py - Lógica del Analizador de tráfico de red (PRGII-PRJ04).

Este módulo NO usa GUI ni matplotlib: solo lee datos y calcula.
La GUI (main) llama a estas funciones y dibuja lo que reciben.

Flujo previsto en el main:
    datos     = leer_csv(ruta)                                   # RF1
    metricas  = calcular_metricas(datos, intervalo)              # RF3, RF5
    estados   = calcular_estados(metricas, umbral_congestion)    # RF3
    informe   = informe_general(metricas, estados)               # RF4
    alertas   = resumen_alertas(metricas, estados, umbral_perd)  # RF6
    # al elegir una interfaz en el selector:
    m = metricas["eth0"]  ->  m["serie_tx"], m["serie_rx"], m["serie_perdidas"]
"""

import csv
import os

# ---------------------------------------------------------------------------
# CONSTANTES Y CRITERIOS (cada decisión pendiente queda aislada acá)
# ---------------------------------------------------------------------------
COLUMNAS = ("timestamp", "interfaz", "bytes_tx", "bytes_rx", "paquetes_descartados")

# Pérdida: tamaño de paquete (MTU, bytes) usado para estimar los paquetes totales.
MTU = 1500

# Capacidad del enlace (Mbps). Confirmada: 100 Mbps para el gráfico de tráfico.
# Ya NO interviene en la regla de congestión (el umbral se ingresa en Mbps);
# se usa solo como referencia de escala del eje Y.
CAPACIDAD_MBPS = 100

# Congestión: ¿se compara el promedio o el pico contra el umbral?
# PENDIENTE confirmar con la cátedra. False = promedio, True = pico.
USAR_PICO_PARA_CONGESTION = False


# ---------------------------------------------------------------------------
# RF1 - Lectura del archivo
# ---------------------------------------------------------------------------
def leer_csv(ruta):
    """Lee trafico.csv y devuelve {interfaz: [fila_minuto, ...]}.

    Cada fila_minuto es un dict con: timestamp, bytes_tx, bytes_rx,
    paquetes_descartados. Lanza ValueError / FileNotFoundError si el archivo
    no es válido (la GUI debería atraparlas y mostrar el mensaje).
    """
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
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Valor no numérico en la fila {numero_fila}") from exc
            datos.setdefault(fila["interfaz"], []).append(registro)

    if not datos:
        raise ValueError("El archivo no contiene registros")
    return datos


# ---------------------------------------------------------------------------
# Utilidades básicas
# ---------------------------------------------------------------------------
def bytes_a_mbps(bytes_por_minuto):
    """Convierte bytes por minuto a Mbps (megabits por segundo, base 10^6)."""
    return bytes_por_minuto * 8 / 60 / 1_000_000


def promedio(valores):
    """Promedio de una lista; devuelve 0.0 si está vacía."""
    valores = list(valores)
    if not valores:
        return 0.0
    return sum(valores) / len(valores)


def recortar_intervalo(filas, intervalo):
    """Devuelve los primeros 'intervalo' minutos (None = todos).

    PENDIENTE confirmar qué significa 'intervalo de análisis' (primeros N
    minutos vs últimos N). Si cambia, se modifica solo esta función.
    """
    if intervalo is None:
        return filas
    if intervalo <= 0:
        raise ValueError("El intervalo debe ser mayor que cero")
    return filas[:intervalo]


# ---------------------------------------------------------------------------
# Series por minuto (alimentan los gráficos de RF5)
# ---------------------------------------------------------------------------
def serie_tx(filas):
    """Lista de tráfico Tx en Mbps, un valor por minuto."""
    return [bytes_a_mbps(f["bytes_tx"]) for f in filas]


def serie_rx(filas):
    """Lista de tráfico Rx en Mbps, un valor por minuto."""
    return [bytes_a_mbps(f["bytes_rx"]) for f in filas]


def serie_perdidas(filas):
    """Lista de pérdida (%) por minuto.

    pérdida = descartados * MTU / (bytes_tx + bytes_rx) * 100
    No se redondea acá: redondear al mostrar (en la GUI).
    """
    resultado = []
    for f in filas:
        total = f["bytes_tx"] + f["bytes_rx"]
        if total > 0:
            resultado.append(f["paquetes_descartados"] * MTU * 100 / total)
        else:
            resultado.append(0.0)
    return resultado


def perdida_periodo(filas):
    """Pérdida (%) sobre todo el período: descartados / paquetes totales * 100."""
    descartados = sum(f["paquetes_descartados"] for f in filas)
    bytes_totales = sum(f["bytes_tx"] + f["bytes_rx"] for f in filas)
    paquetes_totales = bytes_totales / MTU
    if paquetes_totales == 0:
        return 0.0
    return descartados / paquetes_totales * 100


# ---------------------------------------------------------------------------
# Criterios de tráfico (full duplex)
# ---------------------------------------------------------------------------
def pico_trafico(tx, rx):
    """Pico máximo (Mbps): el mayor valor entre ambas direcciones.

    Recibe las series por minuto de Tx y Rx.
    """
    if not tx and not rx:
        return 0.0
    return max(max(tx, default=0.0), max(rx, default=0.0))


def trafico_promedio(prom_tx, prom_rx):
    """Tráfico promedio de la interfaz (Mbps) = media de ambas direcciones.

    PENDIENTE confirmar con la cátedra (la Figura 1 parece usar este criterio).
    """
    return (prom_tx + prom_rx) / 2


# ---------------------------------------------------------------------------
# RF3 / RF5 - Métricas por interfaz
# ---------------------------------------------------------------------------
def calcular_metricas_interfaz(filas):
    """Calcula todo lo de UNA interfaz a partir de sus filas (ya recortadas)."""
    tx = serie_tx(filas)
    rx = serie_rx(filas)
    perdidas = serie_perdidas(filas)
    prom_tx = promedio(tx)
    prom_rx = promedio(rx)
    return {
        "prom_tx": prom_tx,
        "prom_rx": prom_rx,
        "trafico_prom": trafico_promedio(prom_tx, prom_rx),
        "pico": pico_trafico(tx, rx),
        "perdida": perdida_periodo(filas),
        "serie_tx": tx,
        "serie_rx": rx,
        "serie_perdidas": perdidas,
    }


def calcular_metricas(datos, intervalo=None):
    """Métricas de TODAS las interfaces: {interfaz: dict de métricas}.

    Para el selector de la GUI alcanza con usar el resultado y elegir
    metricas[nombre]; los nombres para llenarlo salen de list(metricas).
    """
    metricas = {}
    for interfaz, filas in datos.items():
        filas = recortar_intervalo(filas, intervalo)
        if filas:
            metricas[interfaz] = calcular_metricas_interfaz(filas)
    return metricas


# ---------------------------------------------------------------------------
# RF3 - Estado de cada interfaz
# ---------------------------------------------------------------------------
def estado_interfaz(trafico_mbps, umbral_mbps):
    """'Congestionada' si el tráfico (Mbps) supera el umbral (Mbps).

    Un valor justo igual al umbral cuenta como 'Normal' (comparación estricta).
    """
    if trafico_mbps > umbral_mbps:
        return "Congestionada"
    return "Normal"


def calcular_estados(metricas, umbral_congestion_mbps):
    """{interfaz: 'Congestionada' | 'Normal'} para todas las interfaces.

    umbral_congestion_mbps: umbral en Mbps, tal como lo ingresa el usuario.
    """
    clave = "pico" if USAR_PICO_PARA_CONGESTION else "trafico_prom"
    return {
        nombre: estado_interfaz(m[clave], umbral_congestion_mbps)
        for nombre, m in metricas.items()
    }


# ---------------------------------------------------------------------------
# RF4 - Informe general
# ---------------------------------------------------------------------------
def estado_general(estados):
    """Estado global. Acepta el dict de estados o una lista de estados.

    'Congestionada' si al menos una interfaz lo está; si no, 'Normal'.
    """
    valores = estados.values() if isinstance(estados, dict) else estados
    if "Congestionada" in valores:
        return "Congestionada"
    return "Normal"


def informe_general(metricas, estados):
    """Resumen global: tráfico promedio, pico máximo, pérdida promedio, estado."""
    return {
        "trafico_promedio": promedio(m["trafico_prom"] for m in metricas.values()),
        "pico_maximo": max((m["pico"] for m in metricas.values()), default=0.0),
        "perdida_promedio": promedio(m["perdida"] for m in metricas.values()),
        "estado": estado_general(estados),
    }


# ---------------------------------------------------------------------------
# RF6 - Alertas
# ---------------------------------------------------------------------------
def hay_perdidas(metrica, umbral_perdida):
    pico_minuto = max(metrica["serie_perdidas"], default=0.0)
    return metrica["perdida"] > umbral_perdida or pico_minuto > umbral_perdida


def resumen_alertas(metricas, estados, umbral_perdida):
    congestionadas = [n for n, e in estados.items() if e == "Congestionada"]
    con_perdidas = [n for n, m in metricas.items() if hay_perdidas(m, umbral_perdida)]

    return {
        "congestionadas": len(congestionadas),
        "con_perdidas": con_perdidas,  # lista de nombres; len() para la cantidad
        "mensaje_congestion": f"{len(congestionadas)} interfaz(ces) con congestión detectada",
        "mensaje_perdidas": (
            f"Se detectaron pérdidas en {len(con_perdidas)} interfaz(ces)"
            if con_perdidas
            else "Sin pérdidas detectadas"
        ),
    }


# ---------------------------------------------------------------------------
# PRUEBAS (se ejecutan con:  python analisis.py [ruta_al_csv])
# ---------------------------------------------------------------------------
def _pruebas_unitarias():
    """Valores calculados a mano sobre datos mínimos."""
    # 7.5 MB/min = 1 Mbps
    assert abs(bytes_a_mbps(7_500_000) - 1.0) < 1e-9

    filas = [
        {
            "timestamp": "t0",
            "bytes_tx": 7_500_000,
            "bytes_rx": 15_000_000,
            "paquetes_descartados": 0,
        },
        {
            "timestamp": "t1",
            "bytes_tx": 15_000_000,
            "bytes_rx": 7_500_000,
            "paquetes_descartados": 100,
        },
    ]
    assert serie_tx(filas) == [1.0, 2.0]
    assert serie_rx(filas) == [2.0, 1.0]

    # minuto 1: 100 * 1500 * 100 / 22_500_000
    esperada = 100 * 1500 * 100 / 22_500_000
    per = serie_perdidas(filas)
    assert per[0] == 0.0 and abs(per[1] - esperada) < 1e-9

    # período: 100 descartados sobre 45 MB totales (30 000 paquetes)
    assert abs(perdida_periodo(filas) - 100 / 30_000 * 100) < 1e-9

    # Límites de congestión (umbral = 80 Mbps)
    assert estado_interfaz(80.0, 80) == "Normal"  # justo en el umbral
    assert estado_interfaz(80.01, 80) == "Congestionada"
    assert estado_interfaz(50.0, 40) == "Congestionada"  # el umbral es en Mbps, no en %

    # estado_general con dict (no debe mirar las claves)
    assert (
        estado_general({"eth0": "Normal", "eth1": "Congestionada"}) == "Congestionada"
    )
    assert estado_general({"eth0": "Normal"}) == "Normal"

    # Límite de pérdidas: justo en el umbral NO es alerta
    metricas = {"a": {"perdida": 5.0}, "b": {"perdida": 5.01}}
    estados = {"a": "Normal", "b": "Normal"}
    assert resumen_alertas(metricas, estados, 5)["con_perdidas"] == ["b"]

    # Intervalo
    assert len(recortar_intervalo(filas, 1)) == 1
    assert len(recortar_intervalo(filas, None)) == 2
    # pico_trafico y trafico_promedio (se habían quitado; se vuelven a agregar)
    assert pico_trafico([1.0, 2.0], [2.0, 1.0]) == 2.0
    assert trafico_promedio(1.5, 1.5) == 1.5
    print("Pruebas unitarias: OK")


if __name__ == "__main__":
    import sys

    _pruebas_unitarias()

    ruta = sys.argv[1] if len(sys.argv) > 1 else "trafico.csv"
    if os.path.isfile(ruta):
        datos = leer_csv(ruta)
        metricas = calcular_metricas(datos, intervalo=60)
        estados = calcular_estados(metricas, umbral_congestion_mbps=80)
        informe = informe_general(metricas, estados)
        alertas = resumen_alertas(metricas, estados, umbral_perdida=5)

        print(
            f"\n{'Interfaz':<8}{'Prom (Mbps)':>12}{'Pico (Mbps)':>13}{'Pérd (%)':>10}  Estado"
        )
        for nombre, m in metricas.items():
            print(
                f"{nombre:<8}{m['trafico_prom']:>12.1f}{m['pico']:>13.1f}"
                f"{m['perdida']:>10.2f}  {estados[nombre]}"
            )
        print(
            "\nInforme:",
            {
                k: (round(v, 2) if isinstance(v, float) else v)
                for k, v in informe.items()
            },
        )
        print("Alertas:", alertas)
