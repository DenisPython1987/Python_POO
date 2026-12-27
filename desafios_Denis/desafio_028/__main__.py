from termostato import Termostato
from rich import inspect

def main():
    termo = Termostato()
    termo.temperatura = 21.7
    inspect(termo, private=True, methods=True)


if __name__ == "__main__":
    main()