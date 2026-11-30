from dataclasses import dataclass
import os
os.system("cls")

ARQUIVO = "gestao-cliente.csv"

@dataclass
class cliente:
    nome:str
    email:str
    telefone:str

def salvar_cliente():
    print(" = cadastrar cliente = ")

def mostrar_dados_cliente():
    print(" = todos cliente = ")

while True:
    print("""
1- cadastrar cliente
2- exebir cliente
3- sair
""")
    opcao=int(input("escolha opção desejada:"))
    print()
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_dados_cliente()
        case 3:
            exit()
        case _:
            print("opção invalida")
    input("pressione uma tecla para cutinuar")
    os.system("cls")