
# =====================================================
# EJEMPLO 4: MAGNITUD DEL GRADIENTE (SOBEL X + SOBEL Y)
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
aplicar_filtro_frecuencia = funciones_frecuencia_0200.aplicar_filtro_frecuencia
normalizar_visualizacion = funciones_frecuencia_0200.normalizar_visualizacion
guardar_grafica = funciones_frecuencia_0200.guardar_grafica

# 1. Cargar tu imagen
imagen = cargar_imagen("luso_0200.jfif")

# 2. Definir kernels Sobel X y Sobel Y
sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
], dtype=np.float32)

sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
], dtype=np.float32)

# 3. Aplicar ambos filtros en el dominio de la frecuencia
bordes_x = aplicar_filtro_frecuencia(imagen, sobel_x)
bordes_y = aplicar_filtro_frecuencia(imagen, sobel_y)

# 4. Calcular magnitud total del gradiente
magnitud = np.sqrt(bordes_x**2 + bordes_y**2)

bordes_x_vis = normalizar_visualizacion(bordes_x)
bordes_y_vis = normalizar_visualizacion(bordes_y)
magnitud_vis = normalizar_visualizacion(magnitud)

print("--- EJEMPLO 4 ---")
print("Imagen luso_0200.jfif cargada.")
print("Magnitud del gradiente calculada correctamente.")

# 5. Graficar comparativa completa (2 filas, 2 columnas)
figura, ejes = plt.subplots(2, 2, figsize=(12, 10))

ejes[0, 0].imshow(imagen, cmap="gray")
ejes[0, 0].set_title("1. Imagen Original luso_0200")
ejes[0, 0].axis("off")

ejes[0, 1].imshow(bordes_x_vis, cmap="gray")
ejes[0, 1].set_title("2. Sobel X (Bordes Verticales)")
ejes[0, 1].axis("off")

ejes[1, 0].imshow(bordes_y_vis, cmap="gray")
ejes[1, 0].set_title("3. Sobel Y (Bordes Horizontales)")
ejes[1, 0].axis("off")

ejes[1, 1].imshow(magnitud_vis, cmap="gray")
ejes[1, 1].set_title("4. Magnitud del Gradiente")
ejes[1, 1].axis("off")

plt.tight_layout()

# 6. Guardar y mostrar
guardar_grafica(figura, "04_magnitud_gradiente_0200.png")
plt.show()

print("Alejandra Rivera Valenzuela NC = 0200")
