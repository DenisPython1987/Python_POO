from rich import print
from rich.table import Table


class Gamer:
    """Classe para representar um gamer"""

    def __init__(self, nome: str, nick: str, favoritos: list) -> None:
        self.nome = nome
        self.nick = nick
        self.favoritos = favoritos


    def ficha(self) -> None:
        apresentacao = Table(title="Ficha do Jogador", style="bold blue", width=35)
        apresentacao.add_column("Dados do Gamer", justify="center")
        apresentacao.add_row(f"Nome: {self.nome}")
        apresentacao.add_row("-" * 30)
        apresentacao.add_row(f"Nick: {self.nick}")
        apresentacao.add_row("-" * 30)
        apresentacao.add_row("Jogos favoritos:")
        for jogo in self.favoritos:
            apresentacao.add_row(jogo)
        print(apresentacao)


jogador = Gamer("Denisander", "Supergamerdenis", ("Age of Empires 3", "Restaurant Empires"))
jogador.ficha()