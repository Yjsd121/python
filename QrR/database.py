import mysql.connector

class conexiones:
    def conectar():
        try:
            conexion =mysql.connector.connect(
                user="root",
                password="yjsd348d",
                host="127.0.0.1",
                database="DBPRUEBA",
                port="3306")
            return conexion
        except mysql.connector.Error as error:
            print(error)
            return error

    print(conectar)
