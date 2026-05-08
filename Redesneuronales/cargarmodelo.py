import tensorflow as tf
import os

def cargar_modelo(ruta_modelo):
    if not os.path.exists(ruta_modelo):
        raise FileNotFoundError(f"No se encontró el modelo en la ruta: {ruta_modelo}")
    
    print(f"Cargando modelo desde: {ruta_modelo}")
    modelo = tf.keras.models.load_model(ruta_modelo)
    print("Modelo cargado correctamente.")
    return modelo