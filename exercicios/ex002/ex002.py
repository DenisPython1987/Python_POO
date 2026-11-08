# declaração de classe
class Gafanhoto:
    """
    Essa classe cria um Gafanhoto, que é uma pessoa que tem nome e idade.
    Para criar uma pessoa, use:
    variável = Gafanhoto(nome, idade)
    """
    def __init__(self, nome = 'vazio', idade = 0): #método construtor
        #atributos de instância
        self.nome = nome
        self.idade = idade
    # métodos de instância
    def aniversário(self):
        self.idade += 1

    def __str__(self):
        return f"{self.nome} é gafanhoto(a) e tem {self.idade} anos."

    def __getstate__(self):
        return f'Estado = nome: {self.nome}, idade: {self.idade}'

# declaração de objetos
g1 = Gafanhoto('Maria', 17)
g1.aniversário()
#print(g1.mensagem())

print(g1.__dict__)
print(g1.__getstate__())