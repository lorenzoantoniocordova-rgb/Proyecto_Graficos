import sys
import pandas as pd
import matplotlib.pyplot as plt

from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout,
    QComboBox, QListWidget, QListWidgetItem, QCheckBox, QSlider, QPushButton,
    QFileDialog, QTabWidget, QGroupBox, QTextEdit
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

# ===========================================
#     CLASE PRINCIPAL DEL PROGRAMA (OOP)
# ===========================================
class LACSApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sistema de Análisis de Reservas - LACS")
        self.setGeometry(200, 80, 1600, 900)

        # Widget central
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)

        # Layout principal horizontal (Izquierda/ Derecha)
        layout = QHBoxLayout(self.main_widget)

        # ============= PANELES =============
        self.panel_filtros = self.crear_panel_filtros()
        self.panel_visualizacion = self.crear_panel_visualizacion()

        layout.addWidget(self.panel_filtros, 25)      # 25% del ancho
        layout.addWidget(self.panel_visualizacion, 75) # 75% del ancho

    # ------------------------------------------------------
    # PANEL IZQUIERDO: FILTROS Y OPCIONES
    # ------------------------------------------------------
    def crear_panel_filtros(self):
        panel = QGroupBox("Filtros y Configuración")
        layout = QVBoxLayout()

        # Dropdown: Contrato
        self.cb_contrato = QComboBox()
        self.cb_contrato.addItems(["Seleccionar...", "Contrato A", "Contrato B", "Contrato C"])
        layout.addWidget(QLabel("Contrato:"))
        layout.addWidget(self.cb_contrato)

        # Dropdown: Región
        self.cb_region = QComboBox()
        self.cb_region.addItems(["Seleccionar...", "Norte", "Sur", "Marino", "Terrestre"])
        layout.addWidget(QLabel("Región:"))
        layout.addWidget(self.cb_region)

        # Dropdown: Activo
        self.cb_activo = QComboBox()
        self.cb_activo.addItems(["Seleccionar...", "Activo 1", "Activo 2", "Activo 3"])
        layout.addWidget(QLabel("Activo:"))
        layout.addWidget(self.cb_activo)

        # Dropdown: Campo
        self.cb_campo = QComboBox()
        self.cb_campo.addItems(["Seleccionar...", "Campo Alfa", "Campo Bravo"])
        layout.addWidget(QLabel("Campo:"))
        layout.addWidget(self.cb_campo)

        # Dropdown: Yacimiento
        self.cb_yacimiento = QComboBox()
        self.cb_yacimiento.addItems(["Seleccionar...", "Yac 1", "Yac 2", "Yac 3"])
        layout.addWidget(QLabel("Yacimiento:"))
        layout.addWidget(self.cb_yacimiento)

        # Lista de categorías (selección múltiple)
        layout.addWidget(QLabel("Categorías de Reservas:"))
        self.lista_categorias = QListWidget()
        self.lista_categorias.setSelectionMode(QListWidget.MultiSelection)
        for cat in ["1P Probadas", "2P Probables", "3P Posibles", "No Convencionales", "Contingentes"]:
            self.lista_categorias.addItem(QListWidgetItem(cat))
        layout.addWidget(self.lista_categorias)

        # Checkboxes: tipo de reservas
        self.chk_acumuladas = QCheckBox("Mostrar Reservas Acumuladas")
        self.chk_incrementales = QCheckBox("Mostrar Reservas Incrementales")
        layout.addWidget(self.chk_acumuladas)
        layout.addWidget(self.chk_incrementales)

        # Slider de zoom
        layout.addWidget(QLabel("Zoom en gráficas:"))
        self.slider_zoom = QSlider(Qt.Horizontal)
        self.slider_zoom.setMinimum(1)
        self.slider_zoom.setMaximum(100)
        self.slider_zoom.setValue(50)
        layout.addWidget(self.slider_zoom)

        # Botón actualizar
        btn_actualizar = QPushButton("Actualizar Visualización")
        btn_actualizar.clicked.connect(self.actualizar_visualizacion)
        layout.addWidget(btn_actualizar)

        # Botón cargar mapa
        btn_mapa = QPushButton("Cargar Mapa o Imagen")
        btn_mapa.clicked.connect(self.cargar_imagen)
        layout.addWidget(btn_mapa)

        panel.setLayout(layout)
        return panel

    # ------------------------------------------------------
    # PANEL DERECHO: VISUALIZACIÓN (MAPA Y GRÁFICAS)
    # ------------------------------------------------------
    def crear_panel_visualizacion(self):
        panel = QTabWidget()

        # --- Pestaña Mapa ---
        self.tab_mapa = QWidget()
        map_layout = QVBoxLayout()
        self.label_imagen = QLabel("Aquí se visualizará el mapa...")
        self.label_imagen.setAlignment(Qt.AlignCenter)
        self.label_imagen.setStyleSheet("border: 1px solid black;")
        map_layout.addWidget(self.label_imagen)
        self.tab_mapa.setLayout(map_layout)

        # --- Pestaña Gráficas ---
        self.tab_graficas = QWidget()
        graph_layout = QVBoxLayout()
        self.graph_area = QLabel("Aquí irán las gráficas de producción y pronósticos")
        self.graph_area.setAlignment(Qt.AlignCenter)
        self.graph_area.setStyleSheet("border: 1px solid black;")
        graph_layout.addWidget(self.graph_area)
        self.tab_graficas.setLayout(graph_layout)

        # --- Pestaña Reservas ---
        self.tab_reservas = QWidget()
        reservas_layout = QVBoxLayout()
        self.reservas_area = QLabel("Gráficas de reservas acumuladas por categoría (barras)")
        self.reservas_area.setAlignment(Qt.AlignCenter)
        self.reservas_area.setStyleSheet("border: 1px solid black;")
        reservas_layout.addWidget(self.reservas_area)
        self.tab_reservas.setLayout(reservas_layout)

        # --- Pestaña Inversiones ---
        self.tab_inversiones = QWidget()
        inv_layout = QVBoxLayout()
        self.inversiones_info = QTextEdit()
        self.inversiones_info.setReadOnly(True)
        self.inversiones_info.setText("Aquí aparecerá la información de inversiones:\n\n"
                                      "• Pozos\n"
                                      "• Ductos\n"
                                      "• Plataformas\n"
                                      "• Inversiones futuras\n"
                                      "• Abandono del campo")
        inv_layout.addWidget(self.inversiones_info)
        self.tab_inversiones.setLayout(inv_layout)

        # Agregar pestañas
        panel.addTab(self.tab_mapa, "Mapa / Área")
        panel.addTab(self.tab_graficas, "Producción y Pronóstico")
        panel.addTab(self.tab_reservas, "Reservas Acumuladas / Incrementales")
        panel.addTab(self.tab_inversiones, "Inversiones")

        return panel

    # ------------------------------------------------------
    # CARGAR EXCEL USANDO VARIABLES DEL MAIN
    # ------------------------------------------------------
    def cargar_datos_excel(self, ruta_excel):
        """
        Carga el Excel usando los filtros seleccionados en la interfaz.
        Conecta el GUI con el módulo excel_reader.py
        """
        from src.data_loading.excel_reader import ExcelLoader

        loader = ExcelLoader(ruta_excel)

        categorias_seleccionadas = [i.text() for i in self.lista_categorias.selectedItems()]

        df_filtrado = loader.cargar_con_filtros(
            contrato=self.cb_contrato.currentText() if self.cb_contrato.currentText() != "Seleccionar..." else None,
            region=self.cb_region.currentText() if self.cb_region.currentText() != "Seleccionar..." else None,
            activo=self.cb_activo.currentText() if self.cb_activo.currentText() != "Seleccionar..." else None,
            campo=self.cb_campo.currentText() if self.cb_campo.currentText() != "Seleccionar..." else None,
            yacimiento=self.cb_yacimiento.currentText() if self.cb_yacimiento.currentText() != "Seleccionar..." else None,
            categorias=categorias_seleccionadas,
            acumuladas=self.chk_acumuladas.isChecked(),
            incrementales=self.chk_incrementales.isChecked()
        )

        return df_filtrado




    # ------------------------------------------------------
    # FUNCIÓN PARA CARGAR IMAGEN (MAPA)
    # ------------------------------------------------------
    def cargar_imagen(self):
        file, _ = QFileDialog.getOpenFileName(self, "Seleccionar imagen", "", "Imagenes (*.png *.jpg *.jpeg)")
        if file:
            pix = QPixmap(file).scaled(800, 600, Qt.KeepAspectRatio)
            self.label_imagen.setPixmap(pix)

    # ------------------------------------------------------
    # ACTUALIZAR VISUALIZACIÓN (AÚN SIN CONECTAR A DATOS REALES)
    # ------------------------------------------------------
    def actualizar_visualizacion(self):
        categorias = [i.text() for i in self.lista_categorias.selectedItems()]
        texto = (
            f"Contrato: {self.cb_contrato.currentText()}\n"
            f"Región: {self.cb_region.currentText()}\n"
            f"Activo: {self.cb_activo.currentText()}\n"
            f"Campo: {self.cb_campo.currentText()}\n"
            f"Yacimiento: {self.cb_yacimiento.currentText()}\n"
            f"Categorías: {categorias}\n"
            f"Acumuladas: {self.chk_acumuladas.isChecked()}\n"
            f"Incrementales: {self.chk_incrementales.isChecked()}\n"
            f"Zoom: {self.slider_zoom.value()}%"
        )

        self.graph_area.setText("Generando gráficas...\n\n" + texto)
        self.reservas_area.setText("Actualizando reservas...\n\n" + texto)
        # Aquí defines la ruta a tu archivo Excel
        ruta_excel = "data/raw/reservas.xlsx"
        try:
            df = self.cargar_datos_excel(ruta_excel)
            self.graph_area.setText(str(df.head()))  # Solo para mostrar que sí carga
        except Exception as e:
            self.graph_area.setText(f"Error cargando datos:\n{e}")


# ===========================================
# EJECUCIÓN DEL PROGRAMA
# ===========================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = LACSApp()
    ventana.show()
    sys.exit(app.exec_())
