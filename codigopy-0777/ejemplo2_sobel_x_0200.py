
# =====================================================
# EJEMPLO 2: SOBEL X EN EL DOMINIO DE LA FRECUENCIA
# =====================================================
import os
import importlib.util
import numpy as np
import matplotlib.pyplot as plt
# Alejandra Rivera Valenzuela NC = 0200
ruta_actual = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location(
    "funciones_frecuencia_0200",
    os.path.join(ruta_actual, "funciones-frecuencia-0200.py")
)

funciones_frecuencia_0200 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(funciones_frecuencia_0200)

cargar_imagen = funciones_frecuencia_0200.cargar_imagen
obtener_espectro = funciones_frecuencia_0200.obtener_espectro
aplicar_filtro_frecuencia = funciones_frecuencia_0200.aplicar_filtro_frecuencia
normalizar_visualizacion = funciones_frecuencia_0200.normalizar_visualizacion
guardar_grafica = funciones_frecuencia_0200.guardar_grafica

# 1. Cargar tu imagen
imagen = cargar_imagen("luso_0200.jfif")

# 2. Definir el kernel Sobel X (detecta bordes verticales)
sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
], dtype=np.float32)

# 3. Aplicar filtro en el dominio de la frecuencia
bordes_x = aplicar_filtro_frecuencia(imagen, sobel_x)
bordes_x_vis = normalizar_visualizacion(bordes_x)
espectro_x = obtener_espectro(bordes_x)

print("--- EJEMPLO 2 ---")
print("Imagen luso_0200.jfif cargada.")
print("Filtro Sobel X aplicado en frecuencia.")

# 4. Graficar resultados
figura, ejes = plt.subplots(1, 3, figsize=(15, 5))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original luso_0200")
ejes[0].axis("off")

ejes[1].imshow(espectro_x, cmap="gray")
ejes[1].set_title("Espectro Filtrado (Sobel X)")
ejes[1].axis("off")

ejes[2].imshow(bordes_x_vis, cmap="gray")
ejes[2].set_title("Bordes Verticales (Sobel X)")
ejes[2].axis("off")

plt.tight_layout()

# 5. Guardar y mostrar
guardar_grafica(figura, "02_sobel_x_0200.png")
plt.show()

print("Alejandra Rivera Valenzuela NC = 0200")
