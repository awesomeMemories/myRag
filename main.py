#!/usr/bin/env python3

# main.py
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
# Importamos la UI (Frontend) y la Lógica (Backend)
from gui.ui_ventana import Ui_MainWindow 
from core.procesador import ProcesadorTexto

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Conectamos el botón de la UI a un método del controlador
        self.ui.btn_procesar.clicked.connect(self.ejecutar_logica)

    def ejecutar_logica(self):
        # 1. El frontend obtiene el dato que necesita (ej. abrir un diálogo de archivo)
        ruta, _ = QFileDialog.getOpenFileName(self, "Seleccionar Archivo")
        
        if ruta:
            # 2. Instanciamos la lógica de negocio pasando el dato limpio
            validador = ProcesadorTexto(ruta)
            resultado = validador.contar_palabras()
            
            # 3. El frontend muestra el resultado en la interfaz
            self.ui.lbl_resultado.setText(f"Total de palabras: {resultado}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())

