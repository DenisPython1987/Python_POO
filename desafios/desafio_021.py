from rich import print
from rich.traceback import install

install()

class Caneta:
    """Classe para representar uma caneta"""

    def __init__(self, cor: str) -> None:
        self.cor = cor


    @property
    def cor(self):
        return self._cor

    @cor.setter
    def cor(self, nova_cor: str) -> None:

        cor_convertida = nova_cor.lower()
        if cor_convertida == "vermelho":
            self._cor = "red"
        elif cor_convertida == "verde":
            self._cor = "green"
        elif cor_convertida == "azul":
            self._cor = "blue"
        elif cor_convertida == "amarelo":
            self._cor = "yellow"
        elif cor_convertida == "roxo":
            self._cor = "purple"
        elif cor_convertida == "laranja":
            self._cor = "orange"
        elif cor_convertida == "rosa":
            self._cor = "pink"
        else:
            self._cor = "white"


    def escrever(self, mensagem: str) -> None:
        """Método para escrever com a caneta"""
        print(f"[{self._cor}] {mensagem} [/{self._cor}]")


caneta = Caneta("façljd")
caneta.escrever("Acho que deu certo")