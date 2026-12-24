from moto import Moto
from caminhao import Caminhao
from drone import Drone
from show import Show

def main():
    moto = Moto(50)
    caminhao = Caminhao(5)
    drone = Drone(8)
    show = Show([
        moto.calcular_frete(),
    caminhao.calcular_frete(),
    drone.calcular_frete(),])
    show.apresentacao()

if __name__ == "__main__":
    main()