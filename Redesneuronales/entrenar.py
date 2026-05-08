import numpy as np
import tensorflow as tf
import os
import json

modelo_path = r"C:\Users\yadet\Desktop\ceroacien\python\Redesneuronales\modelos\modelo_colores.keras"

json_path = r"C:\Users\yadet\Desktop\ceroacien\python\Redesneuronales\modelos\colores_entrenamiento.json"


def cargar_datos(json_path):

    with open(json_path, "r") as f:
        datos = json.load(f)

    X = datos["X"]
    y = datos["y"]
    LABELS = datos["labels"]

    return X, y, LABELS


def guardar_datos(X, y, LABELS, json_path):

    json_dir = os.path.dirname(json_path)

    if json_dir:
        os.makedirs(json_dir, exist_ok=True)

    with open(json_path, "w") as f:

        json.dump({
            "X": X,
            "y": y,
            "labels": LABELS
        }, f, indent=4)

    print(f"Datos guardados en: {json_path}")


def entrenar_modelo(
    X,
    y,
    LABELS,
    modelo_path=modelo_path
):

    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.int32)

    model = None

    if os.path.exists(modelo_path):

        print("Cargando modelo existente para reentrenar...")

        try:
            model = tf.keras.models.load_model(modelo_path)

            if model.output_shape[-1] != len(LABELS):
                print("Número de etiquetas cambió. Creando nuevo modelo.")
                model = None

        except Exception as e:

            print("Error cargando modelo viejo:")
            print(e)

            print("Creando nuevo modelo...")
            model = None

    if model is None:

        print("Creando nuevo modelo...")

        model = tf.keras.models.Sequential([

            tf.keras.Input(shape=(3,)),

            tf.keras.layers.Dense(64, activation='relu'),

            tf.keras.layers.Dense(len(LABELS), activation='softmax')
        ])

        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )

    print("Entrenando modelo...")

    model.fit(
        X,
        y,
        epochs=200,
        verbose=True
    )

    modelo_dir = os.path.dirname(modelo_path)

    if modelo_dir:
        os.makedirs(modelo_dir, exist_ok=True)

    model.save(modelo_path)

    print(f"Modelo guardado en: {modelo_path}")


if __name__ == "__main__":

    X, y, LABELS = cargar_datos(json_path)

    print("Datos cargados desde JSON.")

    entrenar_modelo(X, y, LABELS)