from rich import print, inspect

class Pessoa:
    def __init__(self, nome:str='', idade:int=0):
        self.nome = nome
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1


class Aluno(Pessoa):
    def __init__(self, nome:str='', idade:int=0, curso:str='', turma:str=''):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"O aluno {self.nome} acabou de fazer matrícula")


class Professor(Pessoa):
    def __init__(self, nome:str='', idade:int=0, especialidade:str='', nivel:str=''):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"Professor {self.nome} começou a dar aula")


class Funcionario(Pessoa):
    def __init__(self, nome:str='', idade:int=0, cargo:str='', setor:str=''):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"Funcionário {self.nome} acabou de bater ponto")


a1 = Aluno("José", 17, "informática", "TB01")
a1.fazer_aniversario()
a1.fazer_matricula()
#inspect(a1, methods=True)

p1 = Professor("Samuel", 37, "Biologia", "Metrado")
p1.fazer_aniversario()
p1.dar_aula()
#inspect(p1, methods=True)

f1 = Funcionario("Cláudia", 27, "Secretária", "Secretaria")
f1.fazer_aniversario()
f1.bater_ponto()
inspect(f1, methods=True)