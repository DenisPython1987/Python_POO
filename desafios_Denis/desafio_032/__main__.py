from contabancaria import ContaBancaria
from rich import inspect

def main():
    c1 = ContaBancaria(111, "Maria", "12345", 5_000)
    c1.depositar(100)
    inspect(c1)

if __name__ == "__main__":
    main()