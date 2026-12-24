from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Funcionario(ABC):

    SALARIO_MINIMO = 1_612
    INSS = 7.5

    def __init__(self, nome:str, salario_bruto:float|int, salario:float| int=0) -> None:
        self.nome = nome
        self.salario_bruto = salario_bruto
        self.salario = salario

    @abstractmethod
    def calcular_salario(self):
        pass

    def analisar_salario(self) -> None:
        """
        Método para analisar o salário
        :return: None
        """
        salarios_minimos= self.calcular_salario() / Funcionario.SALARIO_MINIMO
        cor = '[blue]' if salarios_minimos >= 1 else '[red]'

        conteudo = (f"{self.nome} recebe [red]R${self.calcular_salario():.2f}[/] que corresponde "
                    f"a {cor}{salarios_minimos:.2f}[/] "
                    f"salários mínimos")
        painel = Panel(conteudo, title="Análise de salário", width=50, style="bold purple")
        print(painel)