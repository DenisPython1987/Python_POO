from bebidaquente import BebidaQuente

class Cha(BebidaQuente):
    """
    Classe para representar um chá
    """

    def misturar(self) -> str:
        """
        Método para misturar a erva desidratada na água quente
        :return: str
        """
        return 'Colocando erva desidratada na água quente'

    def servir(self) -> str:
        """
        Método para servir o chá
        :return: str
        """
        return 'Servindo o chá em uma caneca de porcelana'