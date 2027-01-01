import hashlib
import hmac
import os

class Credencial:
    def __init__(self):
        self.__senha = ''

    @property
    def senha(self) -> str:
        return self.__senha

    @senha.setter
    def senha(self, senha: str) -> None:
        salt = os.urandom(16)
        n, r, p = 2**14, 8, 1
        chave = hashlib.scrypt(senha.encode("utf-8"), salt = salt, n=n, p=p, r=r)
        self.__senha = f"scrypt${n}${r}${p}${salt.hex()}${chave.hex()}"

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