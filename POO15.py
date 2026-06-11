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
# Clase Alumno
class Alumno:
    # Constructor
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
    # Metodo para calcular promedio
    def mostrar_promedio(self):
        promedio = (self.nota1 + self.nota2) / 2
        return promedio
# Crear objeto
alumno1 = Alumno("Mateo", 80, 90)
# Mostrar promedio
print(Fore.CYAN, " 🗒️ Promedio:", alumno1.mostrar_promedio())