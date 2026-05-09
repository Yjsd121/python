import cv2
from pyzbar.pyzbar import decode
import Scraping
import Registros

def capturadatos():
    detectarQR = cv2.QRCodeDetector()
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("No sirve tu cámara")
        exit()

    while True:
        ret, frame = cap.read()

        if not ret:
            print("No se pudo capturar el frame")
            break

        lectura, puntos= detectarQR.detectMulti(frame)
        decoded_objects=decode(frame)
    
        if lectura is True:
            if len(decoded_objects) > 0:
                obj = decoded_objects[0]
    
                codigo_tipo = obj.type
                datos_decodificados = obj.data.decode("utf-8")
    
                print("Tipo de código:", codigo_tipo)
                print("Datos decodificados:", datos_decodificados)
                nombre,apellidos,carnet=Scraping.obtenervalores(datos_decodificados)

                Registros.Registrar.Crear(carnet,nombre,apellidos)
                
                print(nombre,apellidos,carnet)
        
        cv2.imshow("Cámara prueba", frame)
        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    return nombre, apellidos,carnet

capturadatos()