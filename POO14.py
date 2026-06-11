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
# A B S T R A C C I O N
# / / / / / / / / / / / / / / /
# sE CREA UNA CLASE LLAMADA CUENTABANCARIA
class CuentaBancaria:
    #Construscor de la clase
    def __init__(self, saldo):
        # Atributo privado
        # el usuario no debe modificarlo directamente
        self.__saldo = saldo
    # metodo publico para depositar dinero
    def depositar (self, cantidad):
        self.__saldo += cantidad
        print(Fore.GREEN +" Deposito realizado correctamente 🤑")
    # Metodo publico para consultar saldo
    def consultar_saldo(self):
        # devuelve el saldo actual
        return self.__saldo
# crear objeto
cuenta = CuentaBancaria(1000)
# Depositar dinero
cuenta.depositar(500)
# consultar saldo
print(Fore.LIGHTYELLOW_EX + " 💰. Saldo actual: ", cuenta.consultar_saldo())