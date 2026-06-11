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
# P O L I M O R F I S M O
# / / / / / / / / / / / / / / /
# Se crea una clase llamada Perro
class Perro:
    # Se crea el sonido metodo
    # Devuelve el sonido caracteristico del perro
    def sonido(self):
        #retorna el sonido especifico
        return "Guau 🐶🦴"
# Se crea una clase llamada Gato
class Gato:
    # Metodo sonido
    # Tiente el mismo nombre que el metodo de la clase Perro
    def sonido(self):
        #retorna la palabra Miau
        return "Miau 🐈🐭"
# Se crea una lista llamada animales
# dENTRO DE LA LISTA SE ALMACENAN OBJETOS DE DIFERENTES CLASES
animales = [Perro(), Gato()]
# Se recorre cada objeto almacenado en la lista
for animal  in animales:
    print(animal.sonido())