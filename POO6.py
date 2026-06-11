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
# Se crea una clase llamada persona
# La clase sirve como plantilla para crear objetos de tipo Persona
class Persona:
    # Se define el metodo constructor
    # Este metodose ejecuta al crear un objeto
    # self representa elobjeto actual
    # nombre y edad son datos que recibira el objeto
    def __init__(self, nombre, edad):
        # Se crea el atributo nombre dentro del objeto
        # Se almacena el valor recibido en el parametro nombre
        self.nombre = nombre
        # Se crea el atributo edad dentro del objeto
        # Se almacena el valor recibido en el parametro edad
        self.edad = edad
# Se crea un objeto llamado persona1 utilizando la clase Persona
# Se envian dos daos al constructor
# nombre y edad
persona1 = Persona("Mateo", 17)
# Seimprime el valor almacenado en el atributo nombre
print(Fore.MAGENTA, "❤️" , persona1.nombre)