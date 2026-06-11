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
# Fundamentos en Python
# Se crea una clase llamada Perro
# La clasees una plantilla para crear objetos de tipo Perro
class Perro:
    # Se define el constructor de la clase
    # Este metodo se ejecuta cuando se crea un objeto
    # self representa el objeto actual
    # nombre recibe el nombre de perro
    # raza recibe la raza del perro
    def __init__(self, nombre, raza):
        # Se crea el atributo nombre del objeto
        # self.nombre pertenece al objeto
        # se almacena el valor recibido en el parametro nombre
        self.nombre = nombre
        # Se crea el atributo raza del objeto
        # self.raza pertenece al objeto
        # se almacena el valor recibido en el parametro raza
        self.raza = raza