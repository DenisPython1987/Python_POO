from rich import print
from rich.table import Table
from Utilidades.números import moeda



class Churrasco:
    """Classe para mostrar os dados de um churrasco"""

    preco_carne = 82.4
    carne_por_pessoa = 4
    preco_cem_gramas = preco_carne / 10
    preco_por_pessoa = preco_cem_gramas * carne_por_pessoa


    def __init__(self, nome: str, pessoas: int) -> None:
        self.nome = nome
        self.pessoas = pessoas


    def mostrar(self) -> None:
        """Método para mostar os dados do churrasco"""
        informacoes = Table(title="Informações sobre o churrasco", style="bold", border_style="red", width=45)
        informacoes.add_column(f"[blue]{self.nome:=^40}", justify="center")
        informacoes.add_row(f"[green]Quantidade de pessoas = [/][red]{self.pessoas}[/]")
        informacoes.add_row(f"[green]Preço da carne = [/][red]{moeda(self.preco_carne)} / Kg[/]")
        informacoes.add_row(f"[green]Preço por pessoa = [/][red]{moeda(self.preco_por_pessoa)} (400g)[/]")
        informacoes.add_row(f"[green]Preço total do churrasco = [/][red]{moeda(self.preco_por_pessoa * self.pessoas)}[/]")
        print(informacoes)



churras = Churrasco("Churras dos amigos", 20)
churras.mostrar()