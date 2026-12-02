import copy
import json
import os

RUTA = os.path.join(os.path.expanduser("~"), ".config", "redsana", "config.json")
MAX_RECIENTES = 10

VALORES_POR_DEFECTO = {
    "intervalo": 60,
    "umbral_congestion": 80,
    "umbral_perdidas": 5,
    "archivos_recientes": [],
}


def cargar():
    cfg = copy.deepcopy(VALORES_POR_DEFECTO)
    try:
        with open(RUTA, encoding="utf-8") as archivo:
            guardado = json.load(archivo)
    except (OSError, ValueError):
        return cfg

    if isinstance(guardado, dict):
        for clave in cfg:
            if clave in guardado:
                cfg[clave] = guardado[clave]

    if not isinstance(cfg["archivos_recientes"], list):
        cfg["archivos_recientes"] = []
    return cfg


def guardar(cfg):
    os.makedirs(os.path.dirname(RUTA), exist_ok=True)
    with open(RUTA, "w", encoding="utf-8") as archivo:
        json.dump(cfg, archivo, ensure_ascii=False, indent=2)


def agregar_reciente(cfg, ruta):
    nuevos = [ruta] + [r for r in cfg["archivos_recientes"] if r != ruta]
    cfg["archivos_recientes"] = nuevos[:MAX_RECIENTES]
