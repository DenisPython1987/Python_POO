from funcionario import Funcionario

class FuncionarioMensalista(Funcionario):

    def calcular_salario(self) -> float:
        """
        Método para cacular o salário do funcionario
        :return: float
        """
        self.salario = self.salario_bruto - (self.salario_bruto * 0.075)
        return self.salario