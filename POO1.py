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

# Fundamentos de POO en python
# Se crea una clase llamada "Carro"
class Carro:

    # Constructor de la clase
    # Se ejecuta automaticamente al crear un objeto
    def __init__(self, marca, modelo):

        # Se crea el atributo marca y se guarda el valor recibido
        self.marca = marca
        # Se crea el atributo modelo y se guarda en el parametro
        self.modelo = modelo

# Se crea un objeto llamado mi_carro
# La marca sera "Toyota" y el modelo sera "Corolla"
mi_carro = Carro("Toyota", "Corolla")

# Se imprime el atributo marca del objeto mi_carro
print(Fore.BLUE , "🚘" , mi_carro.marca)
# Se imprime el atributo modelo del objeto mi_carro
print(Fore.BLUE , "🚘" ,mi_carro.modelo)