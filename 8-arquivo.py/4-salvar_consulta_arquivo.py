from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class cliente:
    nome:str
    idade:int
    altura:float

    #Salvando em um arquivo
arquivo="dados_novo_cliente.csv"
lista_cliente=[]
def salvar_cliente(novo_cliente):
    with open(arquivo, "a") as arquivo_cliente:
        for cliente in lista_cliente:
            arquivo_cliente.write(f"{cliente.nome}, {cliente.idade}, {cliente.altura}")
            print("cliente Salvo com sucesso")
#lendo  uma arquivo
def ler_dados_cliente():
    lista_cliente.clear()
    with open(arquivo, "r") as arquivo_clinte:
        for linha in arquivo_clinte:
            nome, idade, altura = linha.strip().split(", ")
            lista_cliente.append(cliente(
                nome=nome, idade=int(idade), altura=float(altura)
            ))

    print(" =\n Exebindo os Dados = ")
    for dados in lista_cliente:
        print(f"Nome:{novo_cliente.nome}")
        print(f"idade:{novo_cliente.idade}")
        print(f"altura:{novo_cliente.altura}")
        print("========================")

for i in range(2):
    novo_cliente =cliente(
        nome=input("digite seu nome:"),
        idade=int(input("digite sua idade:")),
        altura=float(input("digite sua altura:"))
    )
lista_cliente.append(novo_cliente)

salvar_cliente(lista_cliente)
ler_dados_cliente()