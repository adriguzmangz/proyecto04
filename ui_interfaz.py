# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Interfaz_Proyecto.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QSpinBox,
    QStatusBar, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_RedSana(object):
    def setupUi(self, RedSana):
        if not RedSana.objectName():
            RedSana.setObjectName(u"RedSana")
        RedSana.resize(1280, 713)
        RedSana.setAutoFillBackground(False)
        self.actionAbrir_CSV = QAction(RedSana)
        self.actionAbrir_CSV.setObjectName(u"actionAbrir_CSV")
        self.actionCerrar_CSV = QAction(RedSana)
        self.actionCerrar_CSV.setObjectName(u"actionCerrar_CSV")
        self.centralwidget = QWidget(RedSana)
        self.centralwidget.setObjectName(u"centralwidget")
        self.groupBox_trafico = QGroupBox(self.centralwidget)
        self.groupBox_trafico.setObjectName(u"groupBox_trafico")
        self.groupBox_trafico.setGeometry(QRect(380, 0, 881, 321))
        self.verticalLayout_4 = QVBoxLayout(self.groupBox_trafico)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.widget_trafico = QWidget(self.groupBox_trafico)
        self.widget_trafico.setObjectName(u"widget_trafico")

        self.verticalLayout_4.addWidget(self.widget_trafico)

        self.groupBox_perdidas = QGroupBox(self.centralwidget)
        self.groupBox_perdidas.setObjectName(u"groupBox_perdidas")
        self.groupBox_perdidas.setGeometry(QRect(380, 330, 881, 181))
        self.verticalLayout_5 = QVBoxLayout(self.groupBox_perdidas)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.widget_perdidas = QWidget(self.groupBox_perdidas)
        self.widget_perdidas.setObjectName(u"widget_perdidas")
        self.label_7 = QLabel(self.widget_perdidas)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(380, -40, 61, 31))

        self.verticalLayout_5.addWidget(self.widget_perdidas)

        self.groupBox_parametros = QGroupBox(self.centralwidget)
        self.groupBox_parametros.setObjectName(u"groupBox_parametros")
        self.groupBox_parametros.setGeometry(QRect(10, 0, 351, 241))
        self.verticalLayout_3 = QVBoxLayout(self.groupBox_parametros)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_2 = QLabel(self.groupBox_parametros)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_3.addWidget(self.label_2)

        self.spin_Intervalo = QSpinBox(self.groupBox_parametros)
        self.spin_Intervalo.setObjectName(u"spin_Intervalo")
        self.spin_Intervalo.setMinimum(1)
        self.spin_Intervalo.setMaximum(1440)

        self.verticalLayout_3.addWidget(self.spin_Intervalo)

        self.label_3 = QLabel(self.groupBox_parametros)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_3.addWidget(self.label_3)

        self.spin_umbral_congestion = QSpinBox(self.groupBox_parametros)
        self.spin_umbral_congestion.setObjectName(u"spin_umbral_congestion")
        self.spin_umbral_congestion.setMinimum(1)
        self.spin_umbral_congestion.setMaximum(100)

        self.verticalLayout_3.addWidget(self.spin_umbral_congestion)

        self.label_4 = QLabel(self.groupBox_parametros)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_3.addWidget(self.label_4)

        self.spin_umbral_perdidas = QSpinBox(self.groupBox_parametros)
        self.spin_umbral_perdidas.setObjectName(u"spin_umbral_perdidas")
        self.spin_umbral_perdidas.setMinimum(1)
        self.spin_umbral_perdidas.setMaximum(100)

        self.verticalLayout_3.addWidget(self.spin_umbral_perdidas)

        self.pushButton_analizar = QPushButton(self.groupBox_parametros)
        self.pushButton_analizar.setObjectName(u"pushButton_analizar")

        self.verticalLayout_3.addWidget(self.pushButton_analizar)

        self.groupBox_interfaces = QGroupBox(self.centralwidget)
        self.groupBox_interfaces.setObjectName(u"groupBox_interfaces")
        self.groupBox_interfaces.setGeometry(QRect(10, 250, 351, 71))
        self.verticalLayout_6 = QVBoxLayout(self.groupBox_interfaces)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.combo_interfaces = QComboBox(self.groupBox_interfaces)
        self.combo_interfaces.setObjectName(u"combo_interfaces")

        self.verticalLayout_6.addWidget(self.combo_interfaces)

        self.groupBox_informe = QGroupBox(self.centralwidget)
        self.groupBox_informe.setObjectName(u"groupBox_informe")
        self.groupBox_informe.setGeometry(QRect(10, 330, 351, 181))
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_informe)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_trafico = QLabel(self.groupBox_informe)
        self.label_trafico.setObjectName(u"label_trafico")

        self.verticalLayout_2.addWidget(self.label_trafico)

        self.label_pico = QLabel(self.groupBox_informe)
        self.label_pico.setObjectName(u"label_pico")

        self.verticalLayout_2.addWidget(self.label_pico)

        self.label_perdidas = QLabel(self.groupBox_informe)
        self.label_perdidas.setObjectName(u"label_perdidas")

        self.verticalLayout_2.addWidget(self.label_perdidas)

        self.label_estado = QLabel(self.groupBox_informe)
        self.label_estado.setObjectName(u"label_estado")

        self.verticalLayout_2.addWidget(self.label_estado)

        self.groupBox_interfaces_2 = QGroupBox(self.centralwidget)
        self.groupBox_interfaces_2.setObjectName(u"groupBox_interfaces_2")
        self.groupBox_interfaces_2.setGeometry(QRect(380, 520, 881, 151))
        self.horizontalLayout = QHBoxLayout(self.groupBox_interfaces_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.table_interfaces = QTableWidget(self.groupBox_interfaces_2)
        if (self.table_interfaces.columnCount() < 5):
            self.table_interfaces.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.table_interfaces.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.table_interfaces.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.table_interfaces.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.table_interfaces.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.table_interfaces.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.table_interfaces.setObjectName(u"table_interfaces")

        self.horizontalLayout.addWidget(self.table_interfaces, 0, Qt.AlignmentFlag.AlignVCenter)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(10, 520, 351, 151))
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_perdidas_interfaces = QLabel(self.groupBox)
        self.label_perdidas_interfaces.setObjectName(u"label_perdidas_interfaces")

        self.verticalLayout.addWidget(self.label_perdidas_interfaces)

        self.label_analisis = QLabel(self.groupBox)
        self.label_analisis.setObjectName(u"label_analisis")

        self.verticalLayout.addWidget(self.label_analisis)

        RedSana.setCentralWidget(self.centralwidget)
        self.groupBox_perdidas.raise_()
        self.groupBox_parametros.raise_()
        self.groupBox_interfaces.raise_()
        self.groupBox_informe.raise_()
        self.groupBox_interfaces_2.raise_()
        self.groupBox.raise_()
        self.groupBox_trafico.raise_()
        self.menubar = QMenuBar(RedSana)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1280, 20))
        self.menuArchivo_RF1 = QMenu(self.menubar)
        self.menuArchivo_RF1.setObjectName(u"menuArchivo_RF1")
        RedSana.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(RedSana)
        self.statusbar.setObjectName(u"statusbar")
        RedSana.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo_RF1.menuAction())
        self.menuArchivo_RF1.addAction(self.actionAbrir_CSV)
        self.menuArchivo_RF1.addAction(self.actionCerrar_CSV)

        self.retranslateUi(RedSana)

        QMetaObject.connectSlotsByName(RedSana)
    # setupUi

    def retranslateUi(self, RedSana):
        RedSana.setWindowTitle(QCoreApplication.translate("RedSana", u"MainWindow", None))
        self.actionAbrir_CSV.setText(QCoreApplication.translate("RedSana", u"Abrir CSV", None))
        self.actionCerrar_CSV.setText(QCoreApplication.translate("RedSana", u"Cerrar CSV", None))
        self.groupBox_trafico.setTitle(QCoreApplication.translate("RedSana", u"TR\u00c1FICO DE LA INTERFAZ SELECCIONADA", None))
        self.groupBox_perdidas.setTitle(QCoreApplication.translate("RedSana", u"P\u00c9RDIDAS DE PAQUETES", None))
        self.label_7.setText(QCoreApplication.translate("RedSana", u"RF5", None))
        self.groupBox_parametros.setTitle(QCoreApplication.translate("RedSana", u"PARAMETROS", None))
        self.label_2.setText(QCoreApplication.translate("RedSana", u"Intervalo de an\u00e1lisis (min):", None))
        self.label_3.setText(QCoreApplication.translate("RedSana", u"Umbral de congesti\u00f3n (Mbps):", None))
        self.label_4.setText(QCoreApplication.translate("RedSana", u"Umbral de p\u00e9rdidas (%):", None))
        self.pushButton_analizar.setText(QCoreApplication.translate("RedSana", u"Analizar", None))
        self.groupBox_interfaces.setTitle(QCoreApplication.translate("RedSana", u"ENLACES / INTERFACES", None))
        self.groupBox_informe.setTitle(QCoreApplication.translate("RedSana", u"INFORME", None))
        self.label_trafico.setText("")
        self.label_pico.setText("")
        self.label_perdidas.setText("")
        self.label_estado.setText("")
        self.groupBox_interfaces_2.setTitle(QCoreApplication.translate("RedSana", u"ESTADO DE LAS INTERFACES", None))
        ___qtablewidgetitem = self.table_interfaces.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("RedSana", u"Interfaz", None))
        ___qtablewidgetitem1 = self.table_interfaces.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("RedSana", u"Tr\u00e1fico Prom. (Mbps)", None))
        ___qtablewidgetitem2 = self.table_interfaces.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("RedSana", u"Pico (Mbps)", None))
        ___qtablewidgetitem3 = self.table_interfaces.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("RedSana", u"P\u00e9rdidas (%)", None))
        ___qtablewidgetitem4 = self.table_interfaces.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("RedSana", u"Estado", None))
        self.groupBox.setTitle(QCoreApplication.translate("RedSana", u"AN\u00c1LISIS", None))
        self.label_perdidas_interfaces.setText("")
        self.label_analisis.setText("")
        self.menuArchivo_RF1.setTitle(QCoreApplication.translate("RedSana", u"Archivo", None))
    # retranslateUi

