from funcionario import Funcionario


class FuncionarioHorista(Funcionario):

    def __init__(
            self,
            nome :str,
            valor_hora: float | int,
            horas_trabalhadas: float | int,
            salario_bruto:float|int=0,
            salario:float|int=0,
            ):
        super().__init__(nome, salario_bruto, salario)
        self.nome = nome
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas
        self.salario_bruto = salario_bruto
        self.salario = salario

    def calcular_salario(self):
        self.salario_bruto = self.valor_hora * self.horas_trabalhadas
        self.salario = self.salario_bruto - (self.salario_bruto * 0.075)
        return self.salario