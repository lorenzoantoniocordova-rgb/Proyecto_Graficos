# ===========================================
# excel_reader.py
# Cargar y validar archivos Excel con filtros
# ===========================================

import pandas as pd
import os

class ExcelLoader:
    def __init__(self, filepath):
        self.filepath = filepath

    # -----------------------------------------
    # VALIDAR ARCHIVO
    # -----------------------------------------
    def validar_archivo(self):
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"El archivo no existe: {self.filepath}")

        if not self.filepath.lower().endswith((".xlsx", ".xls")):
            raise ValueError("El archivo debe ser un Excel (.xlsx o .xls)")

    # -----------------------------------------
    # CARGAR ARCHIVO COMPLETO
    # -----------------------------------------
    def cargar_todo(self):
        self.validar_archivo()
        try:
            df = pd.read_excel(self.filepath)
            return df
        except Exception as e:
            raise Exception(f"Error al leer Excel: {e}")

    # -----------------------------------------
    # CARGAR DATOS APLICANDO FILTROS DEL MAIN
    # -----------------------------------------
    def cargar_con_filtros(
        self,
        contrato=None,
        region=None,
        activo=None,
        campo=None,
        yacimiento=None,
        categorias=None,
        acumuladas=False,
        incrementales=False
    ):
        """
        Esta función devuelve un dataframe filtrado según las selecciones del usuario.
        """

        df = self.cargar_todo()  # Carga base

        # Aplica filtros si existen columnas equivalentes
        if contrato and "Contrato" in df.columns:
            df = df[df["Contrato"] == contrato]

        if region and "Región" in df.columns:
            df = df[df["Región"] == region]

        if activo and "Activo" in df.columns:
            df = df[df["Activo"] == activo]

        if campo and "Campo" in df.columns:
            df = df[df["Campo"] == campo]

        if yacimiento and "Yacimiento" in df.columns:
            df = df[df["Yacimiento"] == yacimiento]

        if categorias and "Categoria" in df.columns:
            df = df[df["Categoria"].isin(categorias)]

        # Agregar columna lógica según selección
        df["MostrarAcumuladas"] = acumuladas
        df["MostrarIncrementales"] = incrementales

        return df
