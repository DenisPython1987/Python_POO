from transporte import Transporte

class Drone(Transporte):

    fator = 9.5

    def __init__(self, distancia: float | int = 0, frete: float| int = 0) -> None:
        super().__init__(distancia, frete)
        self.distancia = distancia
        self.frete = frete

    def calcular_frete(self) -> float | int | str:
        if self.distancia <= 10:
            self.frete = self.distancia * Drone.fator
            return (f'O frete de {type(self).__name__} para a distância de {self.distancia}km'
                    f' fica em R${self.frete:.2f}')
        else:
            return f"A distância de {self.distancia}km é maior que a permitida"