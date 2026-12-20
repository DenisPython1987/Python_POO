from poligono import Poligono
from rich import print
from rich.panel import Panel
import math

class Circulo(Poligono):
    """
    Classe para representar um círculo
    """
    def __init__(self, quantidade_lados: int = 0, raio: float = 0) -> None:
        super().__init__(quantidade_lados)
        self.quantidade_lados = quantidade_lados
        self.raio = raio

    def perimetro(self) -> float | int:
        """
        Método para calcular o perímetro de um círculo
        :return: float
        """
        return 2 * math.pi * self.raio

    def area(self) -> float | int:
        """
        Método para calcular a área de um círculo
        :return: float
        """
        return math.pi * (self.raio ** 2)

    def show(self) -> None:
        """
        Método para mostrar as áreas calculadas
        :return: float
        """
        conteudo = (f"[blue]Perímetro:[/] [red]{self.perimetro():.2f}[/]"
                    f"\n[blue]Raio:[/] [red]{self.area():.2f}[/]")
        painel = Panel(conteudo, title="Círculo", width=20, style="green")
        print(painel)