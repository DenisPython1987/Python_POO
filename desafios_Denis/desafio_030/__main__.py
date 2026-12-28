from credencial import Credencial

def main():
    credencial = Credencial()
    credencial.senha = "123456"
    print(credencial.senha)
    print(credencial.validar_senha("123456", credencial.senha))


if __name__ == "__main__":
    main()