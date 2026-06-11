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
# E N C A P S U L A M I E N T O
# / / / / / / / / / / / / / / /
# Se crea una clase llamada CuentaBancaria
# Esta clase servira como plantilla para crear objetos
# que representen cuentas bancarias
class CuentaBancaria:
    # Constructor de la clase
    # se ejecuta cuando se crea un objeto
    # saldo es un datoque recibira el objeto
    def __init__(self, saldo):
        # Se crea un atributo privado llamado _saldo
        # Los dos guiones bajos indican encapsulamiento
        # el saldo queda protegido dentro del objeto
        self.__saldo = saldo
# Se crea un metodo llamado mostrar_saldo
# Este metodo permitira visualizar el saldo almacenado
def mostrar_saldo (self):
    # Muestra el valor del atributo privado _saldo
    print(self.__saldo)