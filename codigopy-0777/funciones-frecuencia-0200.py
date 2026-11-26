
# =====================================================
# ARCHIVO: funciones-frecuencia-0200.py
# PROPÓSITO: Funciones compartidas para procesamiento en frecuencia
# =====================================================
# Alejandra Rivera Valenzuela NC = 0200
import numpy as np
import cv2
import os
import matplotlib.pyplot as plt

def cargar_imagen(nombre_archivo="luso_0200.jfif"):
    """Carga tu imagen personal en escala de grises."""

    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_imagen = os.path.join(ruta_actual, nombre_archivo)

    imagen = cv2.imread(ruta_imagen, cv2.IMREAD_GRAYSCALE)

    if imagen is None:
        raise FileNotFoundError(
            f"No se pudo cargar la imagen: {ruta_imagen}"
        )

    # Convertir la imagen a valores entre 0 y 1
    imagen = imagen.astype(np.float32) / 255.0

    return imagen


def obtener_espectro(imagen):
    """Calcula la Transformada de Fourier y devuelve el espectro visualizable."""

    # 1. Transformada de Fourier 2D
    f_transform = np.fft.fft2(imagen)

    # 2. Desplazamiento del origen al centro
    f_shift = np.fft.fftshift(f_transform)

    # 3. Magnitud y escala logarítmica
    espectro = 20 * np.log(np.abs(f_shift) + 1)

    return espectro


def aplicar_filtro_frecuencia(imagen, kernel):
    """
    Aplica un kernel en el dominio de la frecuencia.
    Se añade un borde de relleno para evitar artefactos
    de convolución circular.
    """

    pad_size = 1

    # Rellenar la imagen con un borde reflejado
    imagen_padded = np.pad(
        imagen,
        pad_size,
        mode='reflect'
    )

    rows, cols = imagen_padded.shape

    # Crear un kernel del mismo tamaño que la imagen
    kernel_padded = np.zeros(
        (rows, cols),
        dtype=np.float32
    )

    k_rows, k_cols = kernel.shape

    start_r = (rows - k_rows) // 2
    start_c = (cols - k_cols) // 2

    kernel_padded[
        start_r:start_r+k_rows,
        start_c:start_c+k_cols
    ] = kernel

    # Mover el centro del kernel al origen
    kernel_padded_shifted = np.fft.ifftshift(
        kernel_padded
    )

    # Transformada de Fourier de imagen y kernel
    fft_img = np.fft.fft2(imagen_padded)
    fft_ker = np.fft.fft2(kernel_padded_shifted)

    # Multiplicación en el dominio de la frecuencia
    resultado_fft = fft_img * fft_ker

    # Transformada inversa
    resultado_complejo = np.fft.ifft2(resultado_fft)
    resultado_real = np.real(resultado_complejo)

    # Quitar el relleno
    return resultado_real[
        pad_size:-pad_size,
        pad_size:-pad_size
    ]


def normalizar_visualizacion(imagen):
    """Convierte una respuesta de filtro a valores entre 0 y 255."""

    imagen_abs = np.abs(imagen)

    imagen_normalizada = cv2.normalize(
        imagen_abs,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )

    return imagen_normalizada.astype(np.uint8)


def guardar_grafica(figura, nombre_archivo):
    """Guarda una figura dentro de la carpeta resultados-img-0200."""

    ruta_actual = os.path.dirname(os.path.abspath(__file__))

    carpeta = os.path.join(
        ruta_actual,
        "resultados-img-0200"
    )

    os.makedirs(carpeta, exist_ok=True)

    ruta = os.path.join(carpeta, nombre_archivo)

    figura.savefig(
        ruta,
        dpi=150,
        bbox_inches="tight"
    )

    print(f"Imagen guardada correctamente en: {ruta}")


print("Alejandra Rivera Valenzuela NC = 0200")
