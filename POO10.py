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
# Se crea la clase llamada Persona
class Persona:
    # Se define un metodo llamado saludar
    # self representa al objeto que ejecuta el metodo
    # nombre es un parametro que recibira info
    # cuando sea llamado el metodo
    def saludar (self, nombre):

        # Se muestra un mensaje "salida de datos"
        # La f indica una f-string
        # Permite insertar el valor dela variable nombre dentro del texto
        print(Fore.LIGHTMAGENTA_EX + f" 👋 Hola, {nombre} ❤️")
# Se crea un objeto llamado p a partir de la Persona
p = Persona()
# El objeto p ejecuta el metodo saludar ()
# Se evia el valor "Mateo" como argumento
p.saludar("Mateo")