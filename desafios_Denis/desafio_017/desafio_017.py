from rich import print, align
from rich.table import Table
from Utilidades.números import moeda

class Produto:
    """Classe para gerir produtos"""

    def __init__(self, nome: str, preco: float  ) -> None:
        self.nome = nome
        self.preco = preco


    def etiqueta(self):
        """Método para mostrar uma etiqueta do produto"""
        apresentacao = Table(title="Produto", width=35, style="blue")
        apresentacao.add_column("[purple]Etiqueta do Produto[/]", justify="center")
        apresentacao.add_row(f" [red]{self.nome:-^30}[/] ")
        apresentacao.add_row(f"{'[green]-[/]'* 31:^}")
        apresentacao.add_row(f" [red]{moeda(self.preco):-^30}[/] ")
        print(apresentacao)



p1 = Produto("Lápis", 5.35)
p1.etiqueta()