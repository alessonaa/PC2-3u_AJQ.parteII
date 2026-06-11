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

# Fundamentos de POO en Python
# Crear una clase llamada Perro
class Perro:

    # pass indica que la clase esta vacia y que
    # por el momento no tiene atributos ni metodos
    pass