from bebidaquente import BebidaQuente

class Cafe(BebidaQuente):
    """
    Classe para simular um café
    """
    def misturar(self) -> str:
        """
        Método para misturar o pó de café com a água quente
        :return: str
        """
        return 'Misturando a água quente no pó de café'

    def servir(self) -> str:
        """
        Método para servir o café
        :return:
        """
        return 'Servindo o café em uma xícara'
