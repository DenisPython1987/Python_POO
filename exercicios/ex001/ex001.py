# declaração de classe
class Gafanhoto:
    def __init__(self): #método construtor
        #atributos de instância
        self.nome = ''
        self.idade = 0
    # métodos de instância
    def aniversário(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é gafanhoto(a) e tem {self.idade} anos."

# declaração de objetos
g1 = Gafanhoto()
g1.nome = "Maria"
g1.idade = 17
g1.aniversário()
print(g1.mensagem())

g2 = Gafanhoto()
g2.nome = "Mauro"
g2.idade = 53
g2.aniversário()
print(g2.mensagem())