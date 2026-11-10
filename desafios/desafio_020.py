from rich import print
from rich.table import Table


class Gamer:
    """Classe para representar um gamer"""

    def __init__(self, nome: str, nick: str, favoritos: list) -> None:
        self.nome = nome
        self.nick = nick
        self.favoritos = favoritos


    def ficha(self) -> None:
        apresentacao = Table(title=self.nick, style="bold blue", width=35)
        apresentacao.add_column("Dados do Gamer", justify="center")
        apresentacao.add_row(f"Nome: {self.nome}")
        for jogo in self.favoritos:
            apresentacao.add_row(jogo)

