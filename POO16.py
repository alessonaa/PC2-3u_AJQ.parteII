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
# Esta clase servirá como plantilla para crear cuentas bancarias.
class CuentaBancaria:
    # Constructor de la clase. titular recibe el nombre del propietario de la cuenta.
    # saldo=0 indica que si no se envía un saldo, automáticamente iniciará con cero.
    def __init__(self, titular, saldo=0):
        # Atributo público que almacena el nombre del titular.
        self.titular = titular
        # Atributo privado que almacena el saldo.
        # Los dos guiones bajos indican encapsulamiento.
        self.__saldo = saldo
    #Metodo para depositar dinero.
    def depositar(self, cantidad):
        # Suma la cantidad recibida al saldo actual.
        self.__saldo += cantidad
        # Muestra un mensaje confirmando el depósito.
        print(Fore.RESET + f"Depósito de {cantidad} realizado.")
    # Metodo para retirar dinero.
    def retirar(self, cantidad):
        # Verifica si existe saldo suficiente.
        if cantidad <= self.__saldo:
            # Resta la cantidad al saldo disponible.
            self.__saldo -= cantidad
            # Muestra un mensaje de retiro exitoso.
            print(Fore.LIGHTCYAN_EX + "Retiro de {cantidad} realizado.")
        else:
            # Muestra mensaje si el saldo es insuficiente.
            print(Fore.LIGHTMAGENTA_EX +"Saldo insuficiente.")
    # Metodo para mostrar el saldo actual.
    def mostrar_saldo(self):
        # Muestra el saldo disponible.
        print(Fore.YELLOW + f"Saldo disponible: {self.__saldo}")
# Se crea un objeto llamado cuenta.
# Titular = Mateo
# Saldo inicial = 100
cuenta = CuentaBancaria("Mateo", 100)
# Se deposita 50 al saldo.
cuenta.depositar(50)
# Se retiran 30 del saldo.
cuenta.retirar(30)
# Se muestra el saldo final.
cuenta.mostrar_saldo()