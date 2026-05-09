import guizero as gui
import Escaner as esc
cajaprincipal=gui.App(title="Mi primera interface")

Label=gui.Text(cajaprincipal,"Hello World")
boton_principal=gui.PushButton(cajaprincipal,text="Mae soy un boton",command=esc.capturadatos) #ERROR ESTA MIERDA NO FUNCIONA


cajaprincipal.display()