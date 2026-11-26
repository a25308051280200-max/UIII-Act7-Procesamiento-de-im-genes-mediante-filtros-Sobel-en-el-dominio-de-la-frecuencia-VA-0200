
# =====================================================
# EJEMPLO 3: SOBEL Y EN EL DOMINIO DE LA FRECUENCIA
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

# 2. Definir el kernel Sobel Y (detecta bordes horizontales)
sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
], dtype=np.float32)

# 3. Aplicar filtro en el dominio de la frecuencia
bordes_y = aplicar_filtro_frecuencia(imagen, sobel_y)
bordes_y_vis = normalizar_visualizacion(bordes_y)
espectro_y = obtener_espectro(bordes_y)

print("--- EJEMPLO 3 ---")
print("Imagen luso_0200.jfif cargada.")
print("Filtro Sobel Y aplicado en frecuencia.")

# 4. Graficar resultados
figura, ejes = plt.subplots(1, 3, figsize=(15, 5))

ejes[0].imshow(imagen, cmap="gray")
ejes[0].set_title("Imagen Original luso_0200")
ejes[0].axis("off")

ejes[1].imshow(espectro_y, cmap="gray")
ejes[1].set_title("Espectro Filtrado (Sobel Y)")
ejes[1].axis("off")

ejes[2].imshow(bordes_y_vis, cmap="gray")
ejes[2].set_title("Bordes Horizontales (Sobel Y)")
ejes[2].axis("off")

plt.tight_layout()

# 5. Guardar y mostrar
guardar_grafica(figura, "03_sobel_y_0200.png")
plt.show()

print("Alejandra Rivera Valenzuela NC = 0200")
