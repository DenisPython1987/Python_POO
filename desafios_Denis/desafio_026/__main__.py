from funcionario_horista import FuncionarioHorista
from fucionario_mesalista import FuncionarioMensalista

def main():
    funcionario_horista = FuncionarioHorista("José", 15, 180)
    funcionario_horista.analisar_salario()

    funcionario_mesalista = FuncionarioMensalista("Antônia", 7500)
    funcionario_mesalista.analisar_salario()

if __name__ == "__main__":
    main()