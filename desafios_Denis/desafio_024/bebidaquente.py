from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class BebidaQuente(ABC):
    """Classe para representar uma bebida quente"""

    @staticmethod
    def ferver_agua() -> str:
        """
        Método para ferver a água
        :return: None
        """
        return "fervendo a água a 100 graus célcius"

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass

    def preparar(self) -> None:
        """
        Método para preparar a bebida
        :return: None
        """
        conteudo = (f'[purple]{self.ferver_agua()}[/]'
                    f'\n[red]{self.misturar()}[/]'
                    f'\n[blue]{self.servir()}[/]')
        painel = Panel(conteudo, title=type(self).__name__, width=50, style="green")
        print(painel)