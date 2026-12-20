from quadrado import Quadrado
from circulo import Circulo

def main():
    circulo = Circulo(raio=5)
    circulo.show()
    quadrado = Quadrado(lado=5)
    quadrado.show()

if __name__ == '__main__':
    main()