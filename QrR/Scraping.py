import requests
from bs4 import BeautifulSoup


def obtenervalores(URL):
    obtener=requests.get(URL)
    Soup=BeautifulSoup(obtener.text,'html.parser')

    Nombres = Soup.find(text="Nombres:").find_next().text.strip()
    apellidos = Soup.find(text="Apellidos:").find_next().text.strip()
    carnet = Soup.find(text="Carnet:").find_next().text.strip()

    return Nombres,apellidos,carnet




