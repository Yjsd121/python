import cv2
import numpy as np
import json
from cargarmodelo import cargar_modelo


modelo_path = r"C:\Users\yadet\Desktop\ceroacien\python\Redesneuronales\modelos\modelo_colores.keras"
json_path = r"C:\Users\yadet\Desktop\ceroacien\python\Redesneuronales\modelos\colores_entrenamiento.json"


with open(json_path, "r") as f:
    LABELS = json.load(f)["labels"]

model = cargar_modelo(modelo_path)

print("Modelo cargado.")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    h, w, _ = frame.shape
    cx, cy = w // 2, h // 2

    region = frame[cy-5:cy+5, cx-5:cx+5]

    avg_color = np.mean(region, axis=(0, 1)) / 255.0


    rgb_color = avg_color[::-1].reshape(1, 3)

    prediction = model.predict(rgb_color, verbose=True)

    index = np.argmax(prediction)

    if index < len(LABELS):
        label = LABELS[index]
    else:
        label = "Desconocido"


    cv2.putText(
        frame,
        f"Color: {label}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )


    cv2.rectangle(
        frame,
        (cx-5, cy-5),
        (cx+5, cy+5),
        (255, 255, 255),
        1
    )

    cv2.imshow("Reconocimiento de Color", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()