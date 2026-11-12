from rich import print
from rich import inspect

class Funcionario:

    empresa = "Curso em vídeo"

    def __init__(self, nome: str, cargo: str, setor: str) -> None:
        self.nome = nome
        self.cargo = cargo
        self.setor = setor

    def apresentacao(self) -> str:
        return (f"Olá, eu me chamo {self.nome}, sou {self.cargo} no setor {self.setor}"
                f" na empresa {Funcionario.empresa}")


c1 = Funcionario("Denisander", "Escriturário", "Trânsito")
print(c1.apresentacao())
inspect(c1)
inspect(Funcionario)