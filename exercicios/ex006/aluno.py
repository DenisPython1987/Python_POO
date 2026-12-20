from pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, nome:str='', idade:int=0, curso:str='', turma:str=''):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"O aluno {self.nome} acabou de fazer matrícula")