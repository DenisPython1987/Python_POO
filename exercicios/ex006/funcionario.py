from pessoa import Pessoa

class Funcionario(Pessoa):
    def __init__(self, nome:str='', idade:int=0, cargo:str='', setor:str=''):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"Funcionário {self.nome} acabou de bater ponto")