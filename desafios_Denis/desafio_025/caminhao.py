from transporte import Transporte

class Caminhao(Transporte):

    fator = 1.2

    def __init__(self, distancia: float | int = 0, frete: float | int = 0):
        super().__init__(distancia, frete)
        self.distancia = distancia
        self.frete = frete

    def calcular_frete(self) -> float | int | str:
        if self.distancia >= 50:
            self.frete = Caminhao.fator * self.distancia
            return (f"O frete de {type(self).__name__} para a distância de {self.distancia}km"
                    f" fica em R${self.frete:.2f}")
        else:
            return (f"Para a distância de {self.distancia}km,"
                    f" não é possível a modalidade de {type(self).__name__}")