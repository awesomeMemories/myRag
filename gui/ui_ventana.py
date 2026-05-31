# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana_principal.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(400, 200)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.lbl_instrucciones = QLabel(self.centralwidget)
        self.lbl_instrucciones.setObjectName(u"lbl_instrucciones")
        self.lbl_instrucciones.setAlignment(Qt.AlignCenter)
        self.lbl_instrucciones.setWordWrap(True)

        self.verticalLayout.addWidget(self.lbl_instrucciones)

        self.btn_procesar = QPushButton(self.centralwidget)
        self.btn_procesar.setObjectName(u"btn_procesar")

        self.verticalLayout.addWidget(self.btn_procesar)

        self.lbl_resultado = QLabel(self.centralwidget)
        self.lbl_resultado.setObjectName(u"lbl_resultado")
        font = QFont()
        font.setBold(True)
        self.lbl_resultado.setFont(font)
        self.lbl_resultado.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lbl_resultado)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Procesador de Archivos", None))
        self.lbl_instrucciones.setText(QCoreApplication.translate("MainWindow", u"Presion\u00e1 el bot\u00f3n para seleccionar un archivo de texto y contar sus palabras.", None))
        self.btn_procesar.setText(QCoreApplication.translate("MainWindow", u"Seleccionar y Procesar Archivo", None))
        self.lbl_resultado.setText(QCoreApplication.translate("MainWindow", u"Esperando archivo...", None))
    # retranslateUi

