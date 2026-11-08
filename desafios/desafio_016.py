from rich import print


class Funcionario:
    """Classe que desenvolve os dados de um funcionário"""
    empresa = "Vivan Software"


    def __init__(self, nome: str, setor: str, cargo: str) -> None:
        self.nome = nome
        self.setor = setor
        self.cargo = cargo


    def apresentacao(self):
        """
        Método para o funcionário se apresentar
        :return: mensagem do funcionário
        """
        print(f"Olá! Me chamo [red]{self.nome}[/], trabalho como [red]{self.cargo}[/] "
              f"no setor [red]{self.setor}[/] na empresa [blue]{self.empresa}[/]")



colaborador_1 = Funcionario("Denisander", "TI", "Programador")
colaborador_2 = Funcionario("Ana Maria", "Atendimento", "Recepcionista")

colaborador_1.apresentacao()
colaborador_2.apresentacao()