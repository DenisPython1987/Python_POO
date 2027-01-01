

class Retangulo:

    def __init__(self, base: int | float=0, altura: int | float=0) -> None:
        self._base = base
        self._altura = altura
        self.__area = 0
        self.area()


    @property
    def base(self) -> int | float:
        return self._base

    @base.setter
    def base(self, base: int | float):
        self._base = base
        self.area()

    @property
    def altura(self) -> int | float:
        return self._altura

    @altura.setter
    def altura(self, altura: int | float):
        self._altura = altura
        self.area()

    def area(self) -> None:
        self.__area = float(self._altura) * self._base
