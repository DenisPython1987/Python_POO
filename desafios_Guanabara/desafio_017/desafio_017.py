from rich import print
from rich.panel import Panel


class Produto:
    def __init__(self, nome: str, valor: float  ) -> None:
        self.nome = nome
        self.valor = valor

    def __str__(self) -> str:
        return f"{self.nome} custa R${self.valor:,.2f}"


    def etiqueta(self) -> None:
        conteudo = f"{self.nome.center(30, ' ')}"
        conteudo += f"{'-' * 30}"
        precof = f"{self.valor:,.2f}"
        conteudo += f"{precof.center(30, '.')}"
        etiqueta = Panel(conteudo, title="Produto", width=34)
        print(etiqueta)


p1 = Produto("Computador", 3_000.00)
p1.etiqueta()

p2 = Produto("Celular", 2_000.00)
p2.etiqueta()