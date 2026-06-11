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
# Se crea una clase llamada Carro
# La clase servira como plantilla para crear objetos
class Carro:
    # Se crea un atributo clase llamado ruedas
    # Este atributo pertenece a la clase Carro
    # Todos los objetos creados a partir de esta clase
    # compartiran este mismo valor
    ruedas = 4
# Se muestra el valor del atributo de clase ruedas
# No es necesario crear un objeto para acceder a el
# Se accede directamente utilizando el nombre de la clase
print(Fore.CYAN, "🛞", Carro.ruedas)