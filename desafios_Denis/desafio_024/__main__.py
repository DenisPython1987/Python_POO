from cafe import Cafe
from cha import Cha
from leite import Leite

def main():
    cafezinho = Cafe()
    cafezinho.preparar()

    chazinho = Cha()
    chazinho.preparar()

    leitinho = Leite()
    leitinho.preparar()

if __name__ == '__main__':
    main()