from personagem import Personagem
from rich import print
from rich.panel import Panel
from random import randint

class Guerreiro(Personagem):

    def curar(self) -> None:
        """
        Método para aumentar a vida da personagem
        :return: None
        """
        cura = self.fator_cura()
        self.vida += cura
        indice = randint(0, 3)
        curas = ('usou ataduras', 'passou uma pomada', 'usou mertiolate', 'passou álcool 70')
        conteudo = f"{self.nome} {curas[indice]} e recuperou {cura} pontos de vida"
        painel = Panel(conteudo, title="Cura", width=80, style="bold green")
        print(painel)