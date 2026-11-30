from dataclasses import dataclass
import os
os.system("cls")
#onde os dados serão salvo
ARQUIVO = "cliente_gestao.csv"

@dataclass
class cliente:
    nome:str
    email:str
    telefone:str

#funçao para salvar os dados do cliente no arquivo
def salvar_cliente():
    print(" = cadastrar cliente = ")
    try:
        cliente_novo = cliente(
            nome=input("digite seu nome:"),
            email=input("digtie seu email:"),
            telefone=input("digite seu telefone:")
    )
    except ValueError:
        print("alguma opção em branco, tente novamente!")
    with open(ARQUIVO, "a") as arquivo_cliente:
        arquivo_cliente.write(f"{cliente_novo.nome},{cliente_novo.email},{cliente_novo.telefone}\n")
        print("cliente casdastrado com sucesso")

#funçao para acessar todos os dados do cliente no arquivo
def mostrar_dados_cliente():
    try:
        lista_cliente=[]
        with open(ARQUIVO, "r") as arquivo_cliente:
            for linha in arquivo_cliente:
                nome,email,telefone=linha.strip().split(",")
                lista_cliente.append(cliente(nome, email, telefone))
        for dados_cliente in lista_cliente:
            print(" == Todos os clientes == ")
            print(f"nome:{dados_cliente.nome}")
            print(f"email:{dados_cliente.email}")
            print(f"telefone:{dados_cliente.telefone}")
            print("==============================")
    except FileNotFoundError:
        print("nenhum dados inseridos")
    input("clique para cutinuar")
    os.system("cls")

#menu do programa
while True:
    print("""
1- cadastrar cliente
2- exebir cliente
3- sair
""")
    try:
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
    except ValueError:
        print("Formato errado de resposta,tente novamente")
        input("pressione uma tecla para cutinuar")
        os.system("cls")