from guerreiro import Guerreiro
from mago import Mago


def main():
    guerreiro = Guerreiro("Sandoval", 5000)
    mago = Mago("Massaranduba", 4000)
    guerreiro.atacar(mago)
    mago.receber_dano(guerreiro)

if __name__ == "__main__":
    main()



