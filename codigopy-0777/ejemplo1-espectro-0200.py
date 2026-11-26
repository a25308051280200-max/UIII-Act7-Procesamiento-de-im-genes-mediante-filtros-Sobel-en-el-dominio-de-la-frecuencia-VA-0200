
# =====================================================
# EJEMPLO 1: IMAGEN ORIGINAL Y ESPECTRO DE FRECUENCIA
# =====================================================

import os
import importlib.util
import matplotlib.pyplot as plt

# Alejandra Rivera Valenzuela NC = 0200

ruta_actual = os.path.dirname(os.path.abspath(__file__))

# Cargar archivo de funciones
spec = importlib.util.spec_from_file_location(
    "funciones_frecuencia_0200",
    os.path.join(ruta_actual, "funciones-frecuencia-0200.py")
)

funciones_frecuencia_0200 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(funciones_frecuencia_0200)

# Importar funciones del archivo compartido
cargar_imagen = funciones_frecuencia_0200.cargar_imagen
obtener_espectro = funciones_frecuencia_0200.obtener_espectro
guardar_grafica = funciones_frecuencia_0200.guardar_grafica

# 1. Cargar la imagen
ruta_imagen = os.path.join(ruta_actual, "luso_0200.jfif")

imagen = cargar_imagen(ruta_imagen)

# 2. Calcular el espectro de frecuencia
espectro = obtener_espectro(imagen)

# 3. Mostrar dimensiones en consola
print("--- EJEMPLO 1 ---")
print("Imagen luso_0200 cargada.")
print(f"Dimensiones: Alto={imagen.shape[0]}, Ancho={imagen.shape[1]}")

# 4. Crear la figura con 2 subgraficas
figura, ejes = plt.subplots(1, 2, figsize=(12, 6))

# 5. Mostrar imagen original
ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original luso_0200")
ejes[0].axis("off")

# 6. Mostrar espectro de frecuencia
ejes[1].imshow(espectro, cmap="gray")
ejes[1].set_title("Espectro de Frecuencia (Dominio de Frecuencia)")
ejes[1].axis("off")

plt.tight_layout()

# 7. Guardar y mostrar
guardar_grafica(figura, "01_imagen_y_espectro_0200.png")
plt.show()

print("Alejandra Rivera Valenzuela NC = 0200")




