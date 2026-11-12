from rich import print
from rich.traceback import install
from Utilidades.números import leia_int
from Utilidades.apresentação import cabeçalho as ca


install()

class Livro:
    """Classe para simular um livro"""

    def __init__(self, nome: str, total_paginas: int) -> None:
        self.nome = nome
        self.total_paginas = total_paginas
        self.pagina_atual = 0
        self.quantidade = 0


    def aumentar_pagina(self) -> str:
        """Método para aumentar as páginas do livro"""
        self.pagina_atual += 1
        return f"pg{self.pagina_atual}"

    def diminuir_pagina(self) -> str:
        """Método para diminuir as páginas do livro"""
        self.pagina_atual -= 1
        return f"pg{self.pagina_atual}"


    @staticmethod
    def escolha_direcao() -> bool|None:
        """Método para escolher a direção do folhear do livro"""
        while True:
            escolha = str(input("Você deseja avançar ou retroceder na leitura [A, R]: ")).upper().strip()[0]
            if len(escolha) == 0:
                print("Escolha inválida! Digite A para avançar ou R para retroceder.")
                continue
            if escolha == "A":
                return True
            elif escolha == "R":
                return False
            else:
                print("Escolha inválida! Digite A para avançar ou R para retroceder.")
                continue


    def escolha_quantidade(self) -> int:
        """Método para pegar a quantidade desejada de páginas que o usuário quer folhear"""
        self.quantidade = leia_int("Digite a quantidade de páginas que você quer movimentar: ")
        return self.quantidade


    @staticmethod
    def opcao_continuar() -> bool|None:
        """Método para o usuário escolher continuar a leitura do livro"""
        while True:
            opcao = str(input("Deseja continuar a leitura? [S/N]: ")).upper().strip()[0]
            if len(opcao) == 0:
                print("Opção inválida. Digite S para sim ou N para não")
                continue
            if opcao not in "SN":
                print("Opção inválida. Digite S para sim ou N para não")
                continue
            if opcao == "S":
                return True
            if opcao == "N":
                return False


    def imprimir_pagina(self, avancar: bool) -> None:
        """Método para imprimir as páginas na tela"""
        if avancar and self.pagina_atual > self.total_paginas:
            print("Você atingiu o final do livro!")
        if not avancar and self.pagina_atual < 1:
            print("Você está no começo do livro!")
        if avancar and self.pagina_atual <= self.total_paginas:
            for pagina in range(self.quantidade):
                print(self.aumentar_pagina(), end=' ')
                if self.pagina_atual > self.total_paginas:
                    print("\nVocê atingiu o final do livro!")
                    break
        if not avancar and self.pagina_atual > 0:
            for pagina in range(self.quantidade):
                print(self.diminuir_pagina(), end=' ')
                if self.pagina_atual < 1:
                    print("\nVocê está no começo do livro!")
                    break
        print(f"\nVocê está na página {self.pagina_atual}")


    def folhear(self) -> None:
        """Método final que irá ser chamado no programa principal"""
        while True:
            print(f"Você está lendo o livro {self.nome}")
            escolha = self.escolha_direcao()
            self.escolha_quantidade()
            self.imprimir_pagina(escolha)

            opcao = self.opcao_continuar()
            if not opcao:
                break

        ca(f"Obrigado por ler o livro {self.nome}")




leitura = Livro("A arte da guerra", 200)
leitura.folhear()