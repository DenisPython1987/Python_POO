from abc import ABC, abstractmethod
from random import randint
from rich import print
from rich.panel import Panel

class Personagem(ABC):

    golpes = (
        "rodou a baiana",
        "deu um catiripapo",
        "jogou água de chuca",
        "arremessou o salto alto",
        "olhou com olhar fatal")

    def __init__(self, nome:str, vida:int) -> None:
        self.nome = nome
        self.vida = vida

    @staticmethod
    def forca_ataque() -> int:
        """
        Método para gerar a força de ataque
        :return: int
        """
        return randint(1, 100)

    @staticmethod
    def fator_cura() -> int:
        """
        Método para gerar a quantidde de vida a ser restaurada
        :return: int
        """
        return randint(1, 50)

    @staticmethod
    def fator_golpes() -> int:
        """
        Método para gerar o indice do golpe
        :return: int
        """
        return randint(0, 4)

    def receber_dano(self, inimigo:object) -> None:
        """
        Método para retirar vida da personagem
        :return: None
        """
        dano = inimigo.forca_ataque()
        conteudo = f'{self.nome} recebeu {dano} de dano de {inimigo.nome}'
        painel = Panel(conteudo, title="Dano recebido", width=80, style="bold green")
        print(painel)


    def atacar(self, inimigo:object) -> None:
        """
        Método para atacar
        :param inimigo: Objeto que representa a vítima do ataque
        :return: None
        """
        ataque = self.forca_ataque()
        conteudo = f"{self.nome} {Personagem.golpes[self.fator_golpes()]} {inimigo.nome} com um ataque de {ataque}"
        painel = Panel(conteudo, title="Atacar", width=80, style="bold green")
        print(painel)


    @abstractmethod
    def curar(self):
        pass
