from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Transporte(ABC):
    """Classe abstrata de transporte"""

    def __init__(self, distancia: float | int, frete: float | int) -> None:
        self.distancia = distancia
        self.frete = frete

    @abstractmethod
    def calcular_frete(self):
        pass