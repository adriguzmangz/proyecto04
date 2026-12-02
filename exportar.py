import datetime
import os

import analisis as an


def criterios():
    return [
        f"Pérdida: tamaño de paquete (MTU) de {an.MTU} bytes; "
        "pérdida = descartados / paquetes totales del período * 100",
        "Tráfico promedio de la interfaz: media de las medias de Tx y Rx (Mbps)",
        "Pico máximo: mayor valor por minuto entre Tx y Rx (Mbps)",
        "Congestión: "
        + ("pico" if an.USAR_PICO_PARA_CONGESTION else "tráfico promedio")
        + " mayor que el umbral de congestión (Mbps)",
        f"Capacidad de referencia del enlace: {an.CAPACIDAD_MBPS} Mbps",
    ]


def informe_texto(metricas, estados, params, ruta_csv, umbral_perdida):
    lineas = [
        "INFORME DE ANÁLISIS DE TRÁFICO - RedSana",
        f"Fecha: {datetime.datetime.now():%Y-%m-%d %H:%M}",
        f"Archivo: {os.path.basename(ruta_csv) if ruta_csv else '-'}",
        "",
        "PARÁMETROS",
        f"  Intervalo de análisis: {params['intervalo']} min",
        f"  Umbral de congestión: {params['umbral_congestion']} Mbps",
        f"  Umbral de pérdidas: {params['umbral_perdidas']} %",
        "",
        "CRITERIOS USADOS",
    ]
    lineas += ["  - " + c for c in criterios()]

    lineas += [
        "",
        "ESTADO DE LAS INTERFACES",
        f"{'Interfaz':<10}{'Prom (Mbps)':>13}{'Pico (Mbps)':>13}{'Pérd (%)':>10}  Estado",
    ]
    for nombre, m in metricas.items():
        lineas.append(
            f"{nombre:<10}{m['trafico_prom']:>13.1f}{m['pico']:>13.1f}"
            f"{m['perdida']:>10.2f}  {estados[nombre]}"
        )

    alertas = an.resumen_alertas(metricas, estados, umbral_perdida)
    general = an.informe_general(metricas, estados)
    lineas += [
        "",
        "ALERTAS (todas las interfaces)",
        "  " + alertas["mensaje_congestion"],
        "  " + alertas["mensaje_perdidas"],
        "",
        "RESUMEN GENERAL (todas las interfaces)",
        f"  Tráfico promedio: {general['trafico_promedio']:.1f} Mbps",
        f"  Pico máximo: {general['pico_maximo']:.1f} Mbps",
        f"  Pérdidas promedio: {general['perdida_promedio']:.2f} %",
        f"  Estado general: {general['estado']}",
    ]
    return "\n".join(lineas) + "\n"
