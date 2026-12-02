import math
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
    QSizePolicy,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

import analisis as an
from ui_interfaz import Ui_RedSana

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
    # El lienzo no impone su tamaño por defecto: el reparto lo decide la grilla,
    # así los dos gráficos quedan del mismo tamaño.
    lienzo.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
    widget.layout().addWidget(lienzo)
    return lienzo


class MainWindow(QMainWindow, Ui_RedSana):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("RedSana")

        self.datos = None
        self.metricas = {}
        self.estados = {}
        self.params = None      # parámetros usados en el último análisis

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
        """Distribución de la ventana (se arma por código, no en Qt Designer).

        Izquierda: parámetros, selector, informe y análisis (alertas, RF6).
        Derecha: gráfico de tráfico, gráfico de pérdidas (mismo tamaño) y tabla.
        """
        grilla = QGridLayout(self.centralwidget)

        izquierda = QVBoxLayout()
        izquierda.addWidget(self.groupBox_parametros)
        izquierda.addWidget(self.groupBox_interfaces)
        izquierda.addWidget(self.groupBox_informe)
        izquierda.addWidget(self.groupBox)          # ANÁLISIS (alertas)
        izquierda.addStretch()

        panel = QWidget()                           # columna izquierda de ancho fijo
        panel.setLayout(izquierda)
        panel.setFixedWidth(360)
        grilla.addWidget(panel, 0, 0, 3, 1)         # ocupa las tres filas de la derecha

        grilla.addWidget(self.groupBox_trafico, 0, 1)
        grilla.addWidget(self.groupBox_perdidas, 1, 1)
        grilla.addWidget(self.groupBox_interfaces_2, 2, 1)

        grilla.setColumnStretch(1, 1)
        grilla.setRowStretch(0, 2)                  # tráfico
        grilla.setRowStretch(1, 1)                  # pérdidas (igual que tráfico)
        grilla.setRowStretch(2, 1)                  # tabla de estados

        self.widget_trafico.setMinimumHeight(150)
        self.widget_perdidas.setMinimumHeight(150)

        # Los mensajes del cuadro ANÁLISIS son largos para una columna angosta
        self.label_analisis.setWordWrap(True)
        self.label_perdidas_interfaces.setWordWrap(True)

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
        """Ejecuta el análisis completo y actualiza la pantalla."""
        if self.datos is None:
            QMessageBox.warning(self, "Sin datos", "Primero abra un archivo CSV.")
            return

        # RF2: parámetros que elige el usuario en la pantalla
        intervalo = self.spin_Intervalo.value()
        umbral_congestion = self.spin_umbral_congestion.value()
        umbral_perdidas = self.spin_umbral_perdidas.value()

        if intervalo <= 0:
            QMessageBox.warning(self, "Intervalo inválido", "El intervalo debe ser mayor que cero.")
            return

        # Se guardan los parámetros de ESTE análisis: los gráficos dibujan estos
        # umbrales aunque el usuario mueva los spinboxes sin volver a analizar.
        self.params = {
            "intervalo": intervalo,
            "umbral_congestion": umbral_congestion,
            "umbral_perdidas": umbral_perdidas,
        }

        # Cálculos para todas las interfaces (tabla y alertas)
        self.metricas = an.calcular_metricas(self.datos, intervalo)
        self.estados = an.calcular_estados(self.metricas, umbral_congestion)
        alertas = an.resumen_alertas(self.metricas, self.estados, umbral_perdidas)

        self.mostrar_alertas(alertas)   # RF6: barra inferior, global
        self.llenar_tabla()             # RF3: una fila por interfaz
        self.llenar_selector()          # lista de interfaces del combo
        self.actualizar_graficos()      # RF4 y RF5: la interfaz seleccionada

    def llenar_selector(self):
        actual = self.combo_interfaces.currentText()    # interfaz elegida antes de analizar
        self.combo_interfaces.blockSignals(True)
        self.combo_interfaces.clear()
        self.combo_interfaces.addItems(list(self.metricas))
        if actual in self.metricas:                     # si sigue existiendo, se mantiene
            self.combo_interfaces.setCurrentText(actual)
        self.combo_interfaces.blockSignals(False)

    def configurar_tabla(self):
        self.table_interfaces.setColumnCount(len(COLUMNAS_TABLA))
        self.table_interfaces.setHorizontalHeaderLabels(COLUMNAS_TABLA)
        self.table_interfaces.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table_interfaces.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table_interfaces.verticalHeader().setDefaultSectionSize(24)   # filas más bajas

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
                    item.setForeground(QColor("black"))   # legible con tema oscuro
                self.table_interfaces.setItem(fila, columna, item)

    def mostrar_informe(self, nombre):
        """RF4: resumen de la interfaz seleccionada en el combo."""
        m = self.metricas[nombre]
        estado = self.estados[nombre]
        self.label_trafico.setText(f"Tráfico promedio ({nombre}): {m['trafico_prom']:.1f} Mbps")
        self.label_pico.setText(f"Pico máximo ({nombre}): {m['pico']:.1f} Mbps")
        self.label_perdidas.setText(f"Pérdidas promedio ({nombre}): {m['perdida']:.1f} %")

        self.label_estado.setText(f"Estado: {estado}")
        color = "green" if estado == "Normal" else "red"
        self.label_estado.setStyleSheet(f"color: {color}; font-weight: bold;")

    def mostrar_alertas(self, alertas):
        """RF6: mensajes de la barra inferior. Son globales (todas las interfaces)."""
        self.label_analisis.setText(f"Análisis completo: {alertas['mensaje_congestion']}.")
        self.label_perdidas_interfaces.setText(f"RF3 · RF6: {alertas['mensaje_perdidas']}")

    def limpiar_resultados(self):
        self.metricas = {}
        self.estados = {}
        self.params = None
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
        """RF4 y RF5: informe y gráficos de la interfaz seleccionada."""
        nombre = self.combo_interfaces.currentText()
        if not nombre or nombre not in self.metricas:
            self.dibujar_vacio()
            return

        self.mostrar_informe(nombre)    # RF4 de la interfaz elegida

        m = self.metricas[nombre]
        minutos = range(len(m["serie_tx"]))     # eje X: minuto 0, 1, 2...
        # Umbrales del último análisis (no los valores actuales de los spinboxes)
        umbral_cong = self.params["umbral_congestion"]
        umbral_perd = self.params["umbral_perdidas"]
        umbral_mbps = umbral_cong      # el umbral ya se ingresa en Mbps

        # Gráfico de tráfico: Tx, Rx y línea de umbral de congestión
        figura = self.lienzo_trafico.figure
        figura.clear()
        ax = figura.add_subplot(111)
        ax.plot(minutos, m["serie_tx"], color="#1f77b4", marker="o", markersize=3, label="Tx (Mbps)")
        ax.plot(minutos, m["serie_rx"], color="#ff7f0e", marker="s", markersize=3, label="Rx (Mbps)")
        ax.axhline(umbral_mbps, color="red", linestyle="--", label=f"Umbral ({umbral_cong} Mbps)")
        ax.set_xlabel("Tiempo (min)")
        ax.set_ylabel("Tráfico (Mbps)")
        # Escala fija como en el PDF: 0 a 100 Mbps, de 20 en 20.
        # Si algún valor supera 100 (ej. 108 de eth6), el eje sube al múltiplo de 20 siguiente.
        maximo = max(max(m["serie_tx"], default=0), max(m["serie_rx"], default=0))
        tope = max(an.CAPACIDAD_MBPS, math.ceil(maximo / 20) * 20)
        ax.set_ylim(0, tope)
        ax.set_yticks(range(0, tope + 1, 20))
        ax.legend(loc="upper center", ncol=3, fontsize=8)
        self.lienzo_trafico.draw_idle()

        # Gráfico de pérdidas: serie por minuto y línea de umbral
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
    ventana.showMaximized()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
