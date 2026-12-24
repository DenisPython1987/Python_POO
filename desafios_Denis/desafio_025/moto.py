from transporte import Transporte

class Moto(Transporte):

    fator = 0.5

    def __init__(self, distancia:float | int, frete: float|int=0) -> None:
        super().__init__(distancia, frete)
        self.distancia = distancia
        self.frete = frete

    def calcular_frete(self):
        """
        Método para calcular o frete de moto
        :return: float | int
        """
        self.frete = Moto.fator * self.distancia
        return (f'O frete de {type(self).__name__} para a distância de '
                f'{self.distancia}km fica em R${self.frete:.2f}')