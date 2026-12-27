

class Diario:

    def __init__(self, senha: str = 'papaléguas'):
        self.__segredos = []
        self.__senha = senha

    def escrever(self):
        self.__segredos.append(str(input("Insira o segredo: ")))

    def ler(self, senha: str = '') -> None:
        senha = str(input('Digite a senha dos segredos: '))
        if senha == self.__senha:
            for segredo in self.__segredos:
                print(segredo)
        else:
            print("Senha incorreta, tente novamente")