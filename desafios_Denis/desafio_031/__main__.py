from retangulo import Retangulo
from rich import inspect

def main():
    ret = Retangulo()
    ret.altura = 5
    ret.base = 6
    inspect(ret, private=True, methods=True)

if __name__ == "__main__":
    main()