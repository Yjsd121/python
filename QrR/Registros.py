from database import * 

class Registrar:
    def Crear(codigo,nombres,apellidos):
        try:
            cone=conexiones.conectar()
            curso=cone.cursor()
            sql="INSERT INTO registros(codigo,nombres,apellidos) VALUES(%s,%s,%s)"
            val = (codigo, nombres, apellidos)
            curso.execute(sql,val)

            cone.commit()
            print("Datos ingresados correctamente")
            
        except mysql.connector.Error as error:
            print(error)