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
# Se crea una clase llamada Perro
# La clase es una plantilla para crear objetos de tipo Perro
class Perro:
    # Se define un metodo llamado ladra
    # Un metodo es una funcion que pertenece a una clase
    # self representa al objeto que ejecutara el metodo
    def ladrar(self):
        # Muestra en pantalla el sonido del perro
        print("Guau")
print(" 🐶🦴 ")
# Se crea un objeto llamado mi_perro
# a partir de la clase Perro
mi_perro = Perro()
# El objeto mi_perro ejecuta el metodo ladra()
# Al ejecutarse se mostrara el mensaje guau
mi_perro.ladrar()