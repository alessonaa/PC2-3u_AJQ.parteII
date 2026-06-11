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
# Fundamentos de POO
# Metodos
# Se crea una clase llamada Perro
class Perro:
    # Se crea un metodo llamado ladrar
    # Un metodo es una funcion que esta dentro de una clase
    # self representa al objeto que se ejecutara el metodo
    def ladrar(self):
        # Esta instruccion muestra el mensaje
        # En este caso representa el sonido que hace el perro
        print("Guau")

