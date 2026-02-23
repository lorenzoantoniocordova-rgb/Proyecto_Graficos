import os

# Ruta base del proyecto
base_path = r"C:\Users\Equipo 1\Desktop\Proyecto LACS"

# Lista de rutas a crear
folders = [
    "data/raw",
    "data/processed",
    "data/outputs",
    "notebooks",
    "src",
    "src/config",
    "src/data_loading",
    "src/processing",
    "src/calculations",
    "src/visualization",
    "src/reports",
]

def crear_estructura(base, carpetas):
    for folder in carpetas:
        ruta = os.path.join(base, folder)
        os.makedirs(ruta, exist_ok=True)
        print(f"Carpeta creada (o ya existente): {ruta}")

# Crear estructura
crear_estructura(base_path, folders)

# Crear archivos vacíos esenciales
archivos = {
    "src/__init__.py": "",
    "src/config/settings.py": "# Configuración del proyecto\n",
    "src/main.py": "# Punto de entrada del programa\n\nif __name__ == '__main__':\n    print('Proyecto LACS listo.')",
}

for archivo, contenido in archivos.items():
    ruta_archivo = os.path.join(base_path, archivo)
    with open(ruta_archivo, "w", encoding="utf-8") as f:
        f.write(contenido)
    print(f"Archivo creado: {ruta_archivo}")

print("\nEstructura creada exitosamente.")
