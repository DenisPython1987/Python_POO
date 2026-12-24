from rich import print
from rich.panel import Panel

class Show:

    def __init__(self, lista: list) -> None:
        self.lista = lista

    def apresentacao(self) -> None:
        """
        Método para apresentar os fretes
        :return: None
        """
        conteudo = ''
        for indice, valor in enumerate(self.lista):
            if indice == 2:
                conteudo += f'[blue]{valor}[/]'
            else:
                conteudo += f"[blue]{valor}[/]\n"
                conteudo += "[red]-[/]" * 96
                conteudo += "\n"
        painel = Panel(conteudo, title="Fretes", width=100, style="bold green")
        print(painel)