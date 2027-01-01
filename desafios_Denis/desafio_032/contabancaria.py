import hashlib
import hmac
import os
import getpass

class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """
    def __init__(self, numero_id, nome, senha: str, saldo = 0):
        self._numero_id = numero_id
        self._titular = nome
        self.__saldo = saldo
        self.__senha = senha
        self.senha = senha

    def __str__(self):
        return f"Estado atual da conta: {self.__dict__}"

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, senha: str) -> None:
        salt = os.urandom(16)
        n, r, p = 2**14, 8, 1
        chave = hashlib.scrypt(senha.encode("utf-8"), salt = salt, n=n, p=p, r=r)
        self.__senha = f"scrypt${n}${r}${p}${salt.hex()}${chave.hex()}"

    @staticmethod
    def gerar_senha(senha: str) -> str:
        salt = os.urandom(16)
        n, r, p = 2**14, 8, 1
        chave = hashlib.scrypt(senha.encode("utf-8"), salt = salt, n=n, p=p, r=r)
        return f"scrypt${n}${r}${p}${salt.hex()}${chave.hex()}"

    @staticmethod
    def validar_senha(senha: str, armazenado: str) -> bool:
        partes = armazenado.split("$")
        if len(partes) != 6:
            return False
        alg, n_s, r_s, p_s, salt_hex, chave_hex = partes
        if alg != "scrypt":
            return False
        salt = bytes.fromhex(salt_hex)
        chave_esperada = bytes.fromhex(chave_hex)
        chave_atual = hashlib.scrypt(
            senha.encode("utf-8"),
            salt = salt,
            n = int(n_s),
            r = int(r_s),
            p = int(p_s),
        )
        return hmac.compare_digest(chave_esperada, chave_atual)

    @staticmethod
    def pegar_senha() -> str:
        return getpass.getpass('Senha: ')


    @property
    def numero_id(self):
        return self._numero_id

    @numero_id.setter
    def numero_id(self, numero_id) -> None:
        senha = self.__senha
        senha_digitada = self.pegar_senha()
        if self.validar_senha(senha_digitada, senha):
            self._numero_id = numero_id
        else:
            print("Senha incorreta")

    @property
    def saldo(self):
        return self.__saldo


    @saldo.setter
    def saldo(self, saldo):
        if saldo <= 0:
            self.__saldo = 0
        else:
            self.__saldo = saldo

    def depositar(self, valor: float) -> None | str:
        if valor <= 0:
            return "O valor de depósito deve ser positivo"
        else:
            senha_digitada = self.pegar_senha()
            senha = self.__senha
            if self.validar_senha(senha_digitada, senha):
                self.__saldo += valor
            return None

    def sacar(self, valor: float) -> None | str:
        if valor <= 0:
            return "O valor de saque deve ser positivo"
        else:
            senha_digitada = self.pegar_senha()
            senha = self.__senha
            if self.validar_senha(senha_digitada, senha):
                self.__saldo -= valor
            return None

    def teste(self):
        senha_digitada = self.pegar_senha()
        print(senha_digitada)
        print(self.__senha)