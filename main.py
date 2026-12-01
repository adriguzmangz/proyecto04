import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QFileDialog,
    QGridLayout,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QVBoxLayout,
)

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

import analisis as an
from ui_interfaz import Ui_MainWindow

COLUMNAS_TABLA = [
    "Interfaz",
    "Tráfico Prom. (Mbps)",
    "Pico (Mbps)",
    "Pérdidas (%)",
    "Estado",
]

COLOR_NORMAL = QColor("#c8f7c5")
COLOR_CONGESTION = QColor("#fcd5b4")


def montar_grafico(widget):
    if widget.layout() is None:
        widget.setLayout(QVBoxLayout())
    lienzo = FigureCanvasQTAgg(Figure(tight_layout=True))
    widget.layout().addWidget(lienzo)
    return lienzo


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.datos = None
        self.metricas = {}
        self.estados = {}

        self.acomodar_layouts()
        self.lienzo_trafico = montar_grafico(self.widget_trafico)
        self.lienzo_perdidas = montar_grafico(self.widget_perdidas)

        self.actionAbrir_CSV.triggered.connect(self.abrir_csv)
        self.actionCerrar_CSV.triggered.connect(self.cerrar_csv)
        self.pushButton_analizar.clicked.connect(self.analizar)
        self.combo_interfaces.currentTextChanged.connect(self.actualizar_graficos)

        self.configurar_tabla()
        self.limpiar_resultados()
        self.statusBar().showMessage("Abra un archivo CSV para comenzar (Archivo > Abrir CSV)")

    def acomodar_layouts(self):
        grilla = QGridLayout(self.centralwidget)

        izquierda = QVBoxLayout()
        izquierda.addWidget(self.groupBox_parametros)
        izquierda.addWidget(self.groupBox_interfaces)
        izquierda.addWidget(self.groupBox_informe)
        izquierda.addStretch()
        grilla.addLayout(izquierda, 0, 0)

        grilla.addWidget(self.groupBox_trafico, 0, 1)
        grilla.addWidget(self.groupBox_perdidas, 1, 1)
        grilla.addWidget(self.groupBox_interfaces_2, 2, 1)
        grilla.addWidget(self.groupBox, 3, 0, 1, 2)

        grilla.setColumnStretch(1, 1)
        grilla.setRowStretch(0, 2)
        grilla.setRowStretch(1, 1)
        grilla.setRowStretch(2, 1)

        self.widget_trafico.setMinimumHeight(180)
        self.widget_perdidas.setMinimumHeight(150)
