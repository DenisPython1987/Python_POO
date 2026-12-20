from abc import ABC, abstractmethod

class Poligono(ABC):
    """
    Classe abstrata que representa um polígono
    """

    def __init__(self, quantidade_lados: int) -> None:
        self.quantidade_lados = quantidade_lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass