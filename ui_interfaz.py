# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Interfaz_Proyecto.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 720)
        MainWindow.setAutoFillBackground(False)
        self.actionAbrir_CSV = QAction(MainWindow)
        self.actionAbrir_CSV.setObjectName(u"actionAbrir_CSV")
        self.actionCerrar_CSV = QAction(MainWindow)
        self.actionCerrar_CSV.setObjectName(u"actionCerrar_CSV")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.groupBox_trafico = QGroupBox(self.centralwidget)
        self.groupBox_trafico.setObjectName(u"groupBox_trafico")
        self.groupBox_trafico.setGeometry(QRect(380, 0, 881, 191))
        self.verticalLayout_4 = QVBoxLayout(self.groupBox_trafico)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_6 = QLabel(self.groupBox_trafico)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout_4.addWidget(self.label_6)

        self.widget_trafico = QWidget(self.groupBox_trafico)
        self.widget_trafico.setObjectName(u"widget_trafico")

        self.verticalLayout_4.addWidget(self.widget_trafico)

        self.groupBox_perdidas = QGroupBox(self.centralwidget)
        self.groupBox_perdidas.setObjectName(u"groupBox_perdidas")
        self.groupBox_perdidas.setGeometry(QRect(380, 200, 881, 201))
        self.verticalLayout_5 = QVBoxLayout(self.groupBox_perdidas)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_7 = QLabel(self.groupBox_perdidas)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout_5.addWidget(self.label_7)

        self.widget_perdidas = QWidget(self.groupBox_perdidas)
        self.widget_perdidas.setObjectName(u"widget_perdidas")

        self.verticalLayout_5.addWidget(self.widget_perdidas)

        self.groupBox_parametros = QGroupBox(self.centralwidget)
        self.groupBox_parametros.setObjectName(u"groupBox_parametros")
        self.groupBox_parametros.setGeometry(QRect(10, 0, 361, 241))
        self.verticalLayout_3 = QVBoxLayout(self.groupBox_parametros)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label = QLabel(self.groupBox_parametros)
        self.label.setObjectName(u"label")

        self.verticalLayout_3.addWidget(self.label)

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
        self.groupBox_interfaces.setGeometry(QRect(10, 250, 351, 121))
        self.verticalLayout_6 = QVBoxLayout(self.groupBox_interfaces)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_5 = QLabel(self.groupBox_interfaces)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout_6.addWidget(self.label_5)

        self.combo_interfaces = QComboBox(self.groupBox_interfaces)
        self.combo_interfaces.setObjectName(u"combo_interfaces")

        self.verticalLayout_6.addWidget(self.combo_interfaces)

        self.groupBox_informe = QGroupBox(self.centralwidget)
        self.groupBox_informe.setObjectName(u"groupBox_informe")
        self.groupBox_informe.setGeometry(QRect(10, 390, 351, 191))
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_informe)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_9 = QLabel(self.groupBox_informe)
        self.label_9.setObjectName(u"label_9")

        self.verticalLayout_2.addWidget(self.label_9)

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
        self.groupBox_interfaces_2.setGeometry(QRect(380, 410, 881, 181))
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

        self.horizontalLayout.addWidget(self.table_interfaces)

        self.label_8 = QLabel(self.groupBox_interfaces_2)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout.addWidget(self.label_8)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(20, 600, 1241, 101))
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_10 = QLabel(self.groupBox)
        self.label_10.setObjectName(u"label_10")

        self.verticalLayout.addWidget(self.label_10)

        self.label_perdidas_interfaces = QLabel(self.groupBox)
        self.label_perdidas_interfaces.setObjectName(u"label_perdidas_interfaces")

        self.verticalLayout.addWidget(self.label_perdidas_interfaces)

        self.label_analisis = QLabel(self.groupBox)
        self.label_analisis.setObjectName(u"label_analisis")

        self.verticalLayout.addWidget(self.label_analisis)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menuArchivo_RF1 = QMenu(self.menubar)
        self.menuArchivo_RF1.setObjectName(u"menuArchivo_RF1")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo_RF1.menuAction())
        self.menuArchivo_RF1.addAction(self.actionAbrir_CSV)
        self.menuArchivo_RF1.addAction(self.actionCerrar_CSV)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAbrir_CSV.setText(QCoreApplication.translate("MainWindow", u"Abrir CSV", None))
        self.actionCerrar_CSV.setText(QCoreApplication.translate("MainWindow", u"Cerrar CSV", None))
        self.groupBox_trafico.setTitle(QCoreApplication.translate("MainWindow", u"TR\u00c1FICO DE LA INTERFAZ SELECCIONADA", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"RF5", None))
        self.groupBox_perdidas.setTitle(QCoreApplication.translate("MainWindow", u"P\u00c9RDIDAS DE PAQUETES", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"RF5", None))
        self.groupBox_parametros.setTitle(QCoreApplication.translate("MainWindow", u"PARAMETROS", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"RF2", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Intervalo de an\u00e1lisis (min):", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Umbral de congesti\u00f3n (Mbps):", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Umbral de p\u00e9rdidas (%):", None))
        self.pushButton_analizar.setText(QCoreApplication.translate("MainWindow", u"Analizar", None))
        self.groupBox_interfaces.setTitle(QCoreApplication.translate("MainWindow", u"ENLACES / INTERFACES", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"RF5", None))
        self.groupBox_informe.setTitle(QCoreApplication.translate("MainWindow", u"INFORME", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"RF4", None))
        self.label_trafico.setText("")
        self.label_pico.setText("")
        self.label_perdidas.setText("")
        self.label_estado.setText("")
        self.groupBox_interfaces_2.setTitle(QCoreApplication.translate("MainWindow", u"ESTADO DE LAS INTERFACES", None))
        ___qtablewidgetitem = self.table_interfaces.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Interfaz", None))
        ___qtablewidgetitem1 = self.table_interfaces.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Tr\u00e1fico Prom. (Mbps)", None))
        ___qtablewidgetitem2 = self.table_interfaces.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Pico (Mbps)", None))
        ___qtablewidgetitem3 = self.table_interfaces.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"P\u00e9rdidas (%)", None))
        ___qtablewidgetitem4 = self.table_interfaces.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Estado", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"RF3", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"AN\u00c1LISIS", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"RF6", None))
        self.label_perdidas_interfaces.setText("")
        self.label_analisis.setText("")
        self.menuArchivo_RF1.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
    # retranslateUi

