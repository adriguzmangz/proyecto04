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

    def abrir_csv(self):
        ruta, _ = QFileDialog.getOpenFileName(self, "Abrir CSV", "", "Archivos CSV (*.csv)")
        if not ruta:
            return

        try:
            self.datos = an.leer_csv(ruta)
        except (ValueError, FileNotFoundError, OSError) as error:
            QMessageBox.critical(self, "Error al leer el archivo", str(error))
            return

        self.statusBar().showMessage(
            f"Archivo cargado: {os.path.basename(ruta)} ({len(self.datos)} interfaces)"
        )
        self.analizar()

    def cerrar_csv(self):
        self.datos = None
        self.limpiar_resultados()
        self.statusBar().showMessage("Archivo cerrado")

    def analizar(self):
        if self.datos is None:
            QMessageBox.warning(self, "Sin datos", "Primero abra un archivo CSV.")
            return

        intervalo = self.spin_Intervalo.value()
        umbral_congestion = self.spin_umbral_congestion.value()
        umbral_perdidas = self.spin_umbral_perdidas.value()

        if intervalo <= 0:
            QMessageBox.warning(self, "Intervalo inválido", "El intervalo debe ser mayor que cero.")
            return

        self.metricas = an.calcular_metricas(self.datos, intervalo)
        self.estados = an.calcular_estados(self.metricas, umbral_congestion)
        informe = an.informe_general(self.metricas, self.estados)
        alertas = an.resumen_alertas(self.metricas, self.estados, umbral_perdidas)

        self.mostrar_informe(informe, alertas)
        self.llenar_tabla()
        self.llenar_selector()
        self.actualizar_graficos()

    def llenar_selector(self):
        self.combo_interfaces.blockSignals(True)
        self.combo_interfaces.clear()
        self.combo_interfaces.addItems(list(self.metricas))
        self.combo_interfaces.blockSignals(False)

    def configurar_tabla(self):
        self.table_interfaces.setColumnCount(len(COLUMNAS_TABLA))
        self.table_interfaces.setHorizontalHeaderLabels(COLUMNAS_TABLA)
        self.table_interfaces.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table_interfaces.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

    def llenar_tabla(self):
        self.table_interfaces.setRowCount(len(self.metricas))
        for fila, (nombre, m) in enumerate(self.metricas.items()):
            estado = self.estados[nombre]
            valores = [
                nombre,
                f"{m['trafico_prom']:.1f}",
                f"{m['pico']:.1f}",
                f"{m['perdida']:.1f}",
                estado,
            ]
            for columna, valor in enumerate(valores):
                item = QTableWidgetItem(valor)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if columna == 4:
                    color = COLOR_CONGESTION if estado == "Congestionada" else COLOR_NORMAL
                    item.setBackground(color)
                self.table_interfaces.setItem(fila, columna, item)

    def mostrar_informe(self, informe, alertas):
        self.label_trafico.setText(f"Tráfico promedio: {informe['trafico_promedio']:.1f} Mbps")
        self.label_pico.setText(f"Pico máximo: {informe['pico_maximo']:.1f} Mbps")
        self.label_perdidas.setText(f"Pérdidas promedio: {informe['perdida_promedio']:.1f} %")

        self.label_estado.setText(f"Estado: {informe['estado']}")
        color = "green" if informe["estado"] == "Normal" else "red"
        self.label_estado.setStyleSheet(f"color: {color}; font-weight: bold;")

        self.label_analisis.setText(f"Análisis completo: {alertas['mensaje_congestion']}.")
        self.label_perdidas_interfaces.setText(f"RF3 · RF6: {alertas['mensaje_perdidas']}")

    def limpiar_resultados(self):
        self.metricas = {}
        self.estados = {}
        self.table_interfaces.setRowCount(0)
        self.combo_interfaces.blockSignals(True)
        self.combo_interfaces.clear()
        self.combo_interfaces.blockSignals(False)
        self.label_trafico.setText("Tráfico promedio: —")
        self.label_pico.setText("Pico máximo: —")
        self.label_perdidas.setText("Pérdidas promedio: —")
        self.label_estado.setText("Estado: —")
        self.label_estado.setStyleSheet("")
        self.label_analisis.setText("Análisis completo: —")
        self.label_perdidas_interfaces.setText("")
        self.dibujar_vacio()

    def actualizar_graficos(self):
        nombre = self.combo_interfaces.currentText()
        if not nombre or nombre not in self.metricas:
            self.dibujar_vacio()
            return

        m = self.metricas[nombre]
        minutos = range(len(m["serie_tx"]))
        umbral_cong = self.spin_umbral_congestion.value()
        umbral_perd = self.spin_umbral_perdidas.value()
        umbral_mbps = umbral_cong * an.CAPACIDAD_MBPS / 100

        figura = self.lienzo_trafico.figure
        figura.clear()
        ax = figura.add_subplot(111)
        ax.plot(minutos, m["serie_tx"], color="#1f77b4", marker="o", markersize=3, label="Tx (Mbps)")
        ax.plot(minutos, m["serie_rx"], color="#ff7f0e", marker="s", markersize=3, label="Rx (Mbps)")
        ax.axhline(umbral_mbps, color="red", linestyle="--", label=f"Umbral ({umbral_cong}%)")
        ax.set_xlabel("Tiempo (min)")
        ax.set_ylabel("Tráfico (Mbps)")
        ax.legend(loc="upper center", ncol=3, fontsize=8)
        self.lienzo_trafico.draw_idle()

        figura = self.lienzo_perdidas.figure
        figura.clear()
        ax = figura.add_subplot(111)
        ax.plot(minutos, m["serie_perdidas"], color="green", marker="^", markersize=3,
                label="Pérdidas (%)")
        ax.axhline(umbral_perd, color="red", linestyle="--", label=f"Umbral ({umbral_perd}%)")
        ax.set_xlabel("Tiempo (min)")
        ax.set_ylabel("Pérdidas (%)")
        ax.legend(loc="upper center", ncol=2, fontsize=8)
        self.lienzo_perdidas.draw_idle()

    def dibujar_vacio(self):
        for lienzo in (self.lienzo_trafico, self.lienzo_perdidas):
            lienzo.figure.clear()
            lienzo.draw_idle()


def main():
    app = QApplication(sys.argv)
    ventana = MainWindow()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
