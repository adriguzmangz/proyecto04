import math
import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QColor
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QComboBox,
    QFileDialog,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QListWidget,
    QListWidgetItem,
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
import exportar
import preferencias
from ui_interfaz import Ui_RedSana

NOMBRE_APP = "RedSana"
VERSION = "1.1"
INTEGRANTES = ["Adrián (adriguzmangz)", "Joaquín Beccaria", "Integrante 3"]

COLUMNAS_TABLA = [
    "Interfaz",
    "Tráfico Prom. (Mbps)",
    "Pico (Mbps)",
    "Pérdidas (%)",
    "Estado",
]
FILTROS = ["Todas", "Congestionadas", "Con pérdidas"]

COLOR_NORMAL = QColor("#c8f7c5")
COLOR_CONGESTION = QColor("#fcd5b4")


def montar_grafico(widget):
    if widget.layout() is None:
        widget.setLayout(QVBoxLayout())
    lienzo = FigureCanvasQTAgg(Figure(tight_layout=True))
    lienzo.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
    widget.layout().addWidget(lienzo)
    return lienzo


class MainWindow(QMainWindow, Ui_RedSana):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle(NOMBRE_APP)

        self.cfg = preferencias.cargar()
        self.cfg["archivos_recientes"] = [
            r for r in self.cfg["archivos_recientes"] if os.path.isfile(r)
        ]

        self.datos = None
        self.ruta_actual = None
        self.metricas = {}
        self.estados = {}
        self.params = None

        self.acomodar_layouts()
        self.crear_acciones_menu()
        self.lienzo_trafico = montar_grafico(self.widget_trafico)
        self.lienzo_perdidas = montar_grafico(self.widget_perdidas)

        self.spin_Intervalo.setValue(self.cfg["intervalo"])
        self.spin_umbral_congestion.setValue(self.cfg["umbral_congestion"])
        self.spin_umbral_perdidas.setValue(self.cfg["umbral_perdidas"])

        self.actionAbrir_CSV.triggered.connect(self.abrir_csv)
        self.actionCerrar_CSV.triggered.connect(self.cerrar_csv)
        self.pushButton_analizar.clicked.connect(self.analizar)
        self.combo_interfaces.currentTextChanged.connect(self.actualizar_graficos)
        self.combo_filtro.currentIndexChanged.connect(
            lambda _indice: self.llenar_tabla()
        )
        self.lista_recientes.itemDoubleClicked.connect(self.abrir_reciente)

        self.configurar_tabla()
        self.limpiar_resultados()
        self.actualizar_lista_recientes()
        self.statusBar().showMessage(
            "Abra un archivo CSV para comenzar (Archivo > Abrir CSV)"
        )

    def acomodar_layouts(self):
        grilla = QGridLayout(self.centralwidget)

        izquierda = QVBoxLayout()
        izquierda.addWidget(self.groupBox_parametros)
        izquierda.addWidget(self.groupBox_interfaces)
        izquierda.addWidget(self.groupBox_informe)
        izquierda.addWidget(self.groupBox)

        self.groupBox_recientes = QGroupBox("ARCHIVOS RECIENTES")
        capa_recientes = QVBoxLayout(self.groupBox_recientes)
        self.lista_recientes = QListWidget()
        capa_recientes.addWidget(self.lista_recientes)
        izquierda.addWidget(self.groupBox_recientes)
        izquierda.addStretch()

        panel = QWidget()
        panel.setLayout(izquierda)
        panel.setFixedWidth(360)
        grilla.addWidget(panel, 0, 0, 3, 1)

        grilla.addWidget(self.groupBox_trafico, 0, 1)
        grilla.addWidget(self.groupBox_perdidas, 1, 1)
        grilla.addWidget(self.groupBox_interfaces_2, 2, 1)

        grilla.setColumnStretch(1, 1)
        grilla.setRowStretch(0, 2)
        grilla.setRowStretch(1, 1)
        grilla.setRowStretch(2, 1)

        self.widget_trafico.setMinimumHeight(150)
        self.widget_perdidas.setMinimumHeight(150)
        self.label_analisis.setWordWrap(True)
        self.label_perdidas_interfaces.setWordWrap(True)

        self.horizontalLayout.removeWidget(self.table_interfaces)
        contenedor = QWidget()
        vertical = QVBoxLayout(contenedor)
        vertical.setContentsMargins(0, 0, 0, 0)
        fila_filtro = QHBoxLayout()
        fila_filtro.addWidget(QLabel("Mostrar:"))
        self.combo_filtro = QComboBox()
        self.combo_filtro.addItems(FILTROS)
        fila_filtro.addWidget(self.combo_filtro)
        fila_filtro.addStretch()
        vertical.addLayout(fila_filtro)
        vertical.addWidget(self.table_interfaces)
        self.horizontalLayout.addWidget(contenedor)

    def crear_acciones_menu(self):
        self.actionExportar = QAction("Exportar informe...", self)
        self.actionExportar.setShortcut("Ctrl+E")
        self.actionExportar.triggered.connect(self.exportar_informe)

        self.actionAcerca = QAction("Acerca de", self)
        self.actionAcerca.triggered.connect(self.acerca_de)

        self.menuArchivo_RF1.addSeparator()
        self.menuArchivo_RF1.addAction(self.actionExportar)
        self.menuArchivo_RF1.addSeparator()
        self.menuArchivo_RF1.addAction(self.actionAcerca)

    def abrir_csv(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self, "Abrir CSV", "", "Archivos CSV (*.csv)"
        )
        if ruta:
            self.abrir_ruta(ruta)

    def abrir_reciente(self, item):
        self.abrir_ruta(item.data(Qt.ItemDataRole.UserRole))

    def abrir_ruta(self, ruta):
        if not os.path.isfile(ruta):
            QMessageBox.warning(self, "Archivo no encontrado", f"Ya no existe:\n{ruta}")
            self.quitar_reciente(ruta)
            return
        try:
            self.datos = an.leer_csv(ruta)
        except (ValueError, OSError) as error:
            QMessageBox.critical(self, "Error al leer el archivo", str(error))
            return

        self.ruta_actual = ruta
        preferencias.agregar_reciente(self.cfg, ruta)
        self.actualizar_lista_recientes()
        self.statusBar().showMessage(
            f"Archivo cargado: {os.path.basename(ruta)} ({len(self.datos)} interfaces)"
        )
        self.analizar()

    def cerrar_csv(self):
        self.datos = None
        self.ruta_actual = None
        self.limpiar_resultados()
        self.statusBar().showMessage("Archivo cerrado")

    def quitar_reciente(self, ruta):
        self.cfg["archivos_recientes"] = [
            r for r in self.cfg["archivos_recientes"] if r != ruta
        ]
        self.actualizar_lista_recientes()

    def actualizar_lista_recientes(self):
        self.lista_recientes.clear()
        for ruta in self.cfg["archivos_recientes"]:
            item = QListWidgetItem(os.path.basename(ruta))
            item.setToolTip(ruta)
            item.setData(Qt.ItemDataRole.UserRole, ruta)
            self.lista_recientes.addItem(item)

    def analizar(self):
        if self.datos is None:
            QMessageBox.warning(self, "Sin datos", "Primero abra un archivo CSV.")
            return

        intervalo = self.spin_Intervalo.value()
        umbral_congestion = self.spin_umbral_congestion.value()
        umbral_perdidas = self.spin_umbral_perdidas.value()

        self.params = {
            "intervalo": intervalo,
            "umbral_congestion": umbral_congestion,
            "umbral_perdidas": umbral_perdidas,
        }

        self.metricas = an.calcular_metricas(self.datos, intervalo)
        self.estados = an.calcular_estados(self.metricas, umbral_congestion)
        alertas = an.resumen_alertas(self.metricas, self.estados, umbral_perdidas)

        self.guardar_config()
        self.mostrar_alertas(alertas)
        self.llenar_tabla()
        self.llenar_selector()
        self.actualizar_graficos()

    def llenar_selector(self):
        actual = self.combo_interfaces.currentText()
        self.combo_interfaces.blockSignals(True)
        self.combo_interfaces.clear()
        self.combo_interfaces.addItems(list(self.metricas))
        if actual in self.metricas:
            self.combo_interfaces.setCurrentText(actual)
        self.combo_interfaces.blockSignals(False)

    def configurar_tabla(self):
        self.table_interfaces.setColumnCount(len(COLUMNAS_TABLA))
        self.table_interfaces.setHorizontalHeaderLabels(COLUMNAS_TABLA)
        self.table_interfaces.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self.table_interfaces.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table_interfaces.verticalHeader().setDefaultSectionSize(24)

    def interfaces_visibles(self):
        filtro = self.combo_filtro.currentText()
        umbral_perdidas = self.params["umbral_perdidas"] if self.params else 0
        visibles = []
        for nombre, m in self.metricas.items():
            if filtro == "Congestionadas" and self.estados[nombre] != "Congestionada":
                continue
            if filtro == "Con pérdidas" and not an.hay_perdidas(m, umbral_perdidas):
                continue
            visibles.append(nombre)
        return visibles

    def llenar_tabla(self):
        visibles = self.interfaces_visibles()
        self.table_interfaces.setRowCount(len(visibles))
        for fila, nombre in enumerate(visibles):
            m = self.metricas[nombre]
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
                    color = (
                        COLOR_CONGESTION if estado == "Congestionada" else COLOR_NORMAL
                    )
                    item.setBackground(color)
                    item.setForeground(QColor("black"))
                self.table_interfaces.setItem(fila, columna, item)

    def mostrar_informe(self, nombre):
        m = self.metricas[nombre]
        estado = self.estados[nombre]
        self.label_trafico.setText(
            f"Tráfico promedio ({nombre}): {m['trafico_prom']:.1f} Mbps"
        )
        self.label_pico.setText(f"Pico máximo ({nombre}): {m['pico']:.1f} Mbps")
        self.label_perdidas.setText(
            f"Pérdidas promedio ({nombre}): {m['perdida']:.1f} %"
        )
        self.label_estado.setText(f"Estado: {estado}")
        color = "green" if estado == "Normal" else "red"
        self.label_estado.setStyleSheet(f"color: {color}; font-weight: bold;")

    def mostrar_alertas(self, alertas):
        self.label_analisis.setText(
            f"Análisis completo: {alertas['mensaje_congestion']}."
        )
        self.label_perdidas_interfaces.setText(
            f"RF3 · RF6: {alertas['mensaje_perdidas']}"
        )

    def actualizar_graficos(self):
        nombre = self.combo_interfaces.currentText()
        if not nombre or nombre not in self.metricas:
            self.dibujar_vacio()
            return

        self.mostrar_informe(nombre)

        m = self.metricas[nombre]
        minutos = range(len(m["serie_tx"]))
        umbral = self.params["umbral_congestion"]
        umbral_perdidas = self.params["umbral_perdidas"]
        maximo_por_minuto = [
            max(tx, rx) for tx, rx in zip(m["serie_tx"], m["serie_rx"])
        ]

        figura = self.lienzo_trafico.figure
        figura.clear()
        ax = figura.add_subplot(111)
        ax.plot(
            minutos,
            m["serie_tx"],
            color="#1f77b4",
            marker="o",
            markersize=3,
            label="Tx (Mbps)",
        )
        ax.plot(
            minutos,
            m["serie_rx"],
            color="#ff7f0e",
            marker="s",
            markersize=3,
            label="Rx (Mbps)",
        )
        ax.axhline(umbral, color="red", linestyle="--", label=f"Umbral ({umbral} Mbps)")

        sobre = [i for i, v in enumerate(maximo_por_minuto) if v > umbral]
        if sobre:
            ax.scatter(
                sobre,
                [maximo_por_minuto[i] for i in sobre],
                color="purple",
                s=45,
                zorder=5,
                label=f"Minutos sobre umbral ({len(sobre)})",
            )

        ax.set_xlabel("Tiempo (min)")
        ax.set_ylabel("Tráfico (Mbps)")
        maximo = max(maximo_por_minuto, default=0)
        tope = max(an.CAPACIDAD_MBPS, math.ceil(maximo / 20) * 20)
        ax.set_ylim(0, tope)
        ax.set_yticks(range(0, tope + 1, 20))
        ax.legend(loc="upper center", ncol=2, fontsize=8)
        self.lienzo_trafico.draw_idle()

        figura = self.lienzo_perdidas.figure
        figura.clear()
        ax = figura.add_subplot(111)
        ax.plot(
            minutos,
            m["serie_perdidas"],
            color="green",
            marker="^",
            markersize=3,
            label="Pérdidas (%)",
        )
        ax.axhline(
            umbral_perdidas,
            color="red",
            linestyle="--",
            label=f"Umbral ({umbral_perdidas}%)",
        )
        ax.set_xlabel("Tiempo (min)")
        ax.set_ylabel("Pérdidas (%)")
        ax.legend(loc="upper center", ncol=2, fontsize=8)
        self.lienzo_perdidas.draw_idle()

    def dibujar_vacio(self):
        for lienzo in (self.lienzo_trafico, self.lienzo_perdidas):
            lienzo.figure.clear()
            lienzo.draw_idle()

    def exportar_informe(self):
        if not self.metricas:
            QMessageBox.warning(self, "Sin análisis", "Primero analice un archivo.")
            return
        ruta, _ = QFileDialog.getSaveFileName(
            self, "Exportar informe", "informe_redsana.txt", "Texto (*.txt)"
        )
        if not ruta:
            return
        if not ruta.lower().endswith(".txt"):
            ruta += ".txt"
        texto = exportar.informe_texto(
            self.metricas,
            self.estados,
            self.params,
            self.ruta_actual,
            self.params["umbral_perdidas"],
        )
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write(texto)
        except OSError as error:
            QMessageBox.critical(self, "No se pudo exportar", str(error))
            return
        self.statusBar().showMessage(f"Informe exportado: {ruta}", 8000)

    def acerca_de(self):
        QMessageBox.about(
            self,
            f"Acerca de {NOMBRE_APP}",
            f"<b>{NOMBRE_APP}</b> versión {VERSION}<br>"
            "Analizador de tráfico de red (PRGII-PRJ04)<br><br>"
            "<b>Integrantes:</b><br>" + "<br>".join(INTEGRANTES),
        )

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

    def guardar_config(self):
        self.cfg["intervalo"] = self.spin_Intervalo.value()
        self.cfg["umbral_congestion"] = self.spin_umbral_congestion.value()
        self.cfg["umbral_perdidas"] = self.spin_umbral_perdidas.value()
        try:
            preferencias.guardar(self.cfg)
        except OSError:
            self.statusBar().showMessage("No se pudo guardar la configuración", 5000)

    def closeEvent(self, evento):
        self.guardar_config()
        super().closeEvent(evento)


def main():
    app = QApplication(sys.argv)
    ventana = MainWindow()
    ventana.showMaximized()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
