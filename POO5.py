# -----------------------------------------------
#               A L E S S A N D R A
# -----------------------------------------------
import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("- A l e s s i t a - ")
print(Fore.LIGHTMAGENTA_EX + titulo + Style.RESET_ALL)
# Se crea una clase
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase
class NombreClase:
    # Se define el metodo constructor
    # __init__ se ejecuta al crear un objeto
    # self representa al objeto actual
    # atributo1 y 2 son parametros que recibira el constructor
    def __init__ (self, atributo1, atributo2):
        # Se crea el atributo 1 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo 1
        self.atributo1 = atributo1
        # Se crea el atributo 2 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo 2
        self.atributo2 = atributo2