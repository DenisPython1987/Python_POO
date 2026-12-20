from poligono import Poligono
from rich import print
from rich.panel import Panel

class Quadrado(Poligono):
    """
    Classe que trabalha com um quadrado
    """

    def __init__(self, quantidade_lados: int = 4, lado: int = 0) -> None:
        super().__init__(quantidade_lados)
        self.quantidade_lados = quantidade_lados
        self.lado = lado

    def perimetro(self) -> float | int:
        """
        Método que calcula o perímetro de um quadrado
        :return: float | int
        """
        return self.quantidade_lados * self.lado

    def area(self) -> float | int :
        """
        Método que calcula a área de um quadrado
        :return: float | int
        """
        return self.lado ** 2

    def show(self) -> None:
        """
        Método para mostrar o perímetro e a área de um quadrado na tela
        :return: None
        """
        conteudo = (f"[blue]Perímetro:[/] [red]{self.perimetro()}[/]"
                    f"\n[blue]Área:[/] [red]{self.area()}[/]")
        painel = Panel(conteudo, title="Quadrado", width=20, style="green")
        print(painel)