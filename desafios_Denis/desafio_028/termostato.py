from math import floor, ceil

class Termostato:
    def __init__(self, temperatura: float | int=24):
        self.__temperatura = temperatura

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, valor: float | int=24):
        if valor < 16:
            self.__temperatura = 16
        elif valor > 30:
            self.__temperatura = 30
        elif valor - (floor(valor)) > 0.5:
            self.__temperatura = ceil(valor)
        elif valor % 0.5 != 0:
            self.__temperatura = floor(valor)
        else:
            self.__temperatura = valor


    @property
    def ftemperatura(self):
        return f"{self.__temperatura}ºC"