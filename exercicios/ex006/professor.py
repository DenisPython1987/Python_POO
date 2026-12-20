from pessoa import Pessoa

class Professor(Pessoa):
    def __init__(self, nome:str='', idade:int=0, especialidade:str='', nivel:str=''):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"Professor {self.nome} começou a dar aula")