import csv
import os

MTU_DEFECTO = 1500
COLUMNAS = ("timestamp", "interfaz", "bytes_tx", "bytes_rx", "paquetes_descartados")
INCLUIR_RX_EN_TRAFICO = False
