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
# H E R E N C I A
# / / / / / / / / / / / / / / /
# Se crea una clase Animal
class Animal:
    # Se define un metodo llamado sonido
    def sonido(self):
        #Retorna el texto "sonido generico"
        return "sonido generico"
# Se crea una clase llamada Perro
# Entre () se indica que perro hereda de animal
class Perro(Animal):
    # Se crea nuevamente el sonido metodo
    def sonido(self):
        #retorna el sonido especifico
        return " Guau 🐶"
# Se crea un objeto llamado mi_perro usando la clase
mi_perro = Perro()
# Se ejecuta el metodo Sonido() del objeto
# Como perro tiene su propio metodo se ejecuta el de la clase perro
print(mi_perro.sonido())