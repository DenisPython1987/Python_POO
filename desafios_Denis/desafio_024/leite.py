from bebidaquente import BebidaQuente

class Leite(BebidaQuente):
    """
    Classe para representar o leite quente
    """

    def misturar(self) -> str:
        """
        Método para misturar o leite com o café
        :return: str
        """
        return 'Misturando o leite com o café'

    def servir(self) -> str:
        """
        Método para servir com o leite com o café
        :return: str
        """
        return 'Servindo o leite com café em um copo americano'