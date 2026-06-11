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
# Atributos de instancia
# Se crea una clase llamada Carro
# La clase sirve como plantilla para crear objetos
class Carro:
    # Se define el constructor de la clase
    # Este metodo se ejecuta cuando se crea un objeto
    # self representa el objeto actual
    # color es un dato que recibira el objeto
    def __init__(self, color):
        # Se crea un atributo de instancia llamado color
        # El atributo pertenece unicamente al objeto que se esta creando
        # Se almacena el valor recibido en el parametro
        self.color = color