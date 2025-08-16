from os import system

contatos = []

def mensagem(texto):
    system("cls")
    print("---------------------------")
    print(texto)
    print("---------------------------")
    print("\nENTER para continuar...")
    input()
    return

def adicionar_contato(contatos):
    nome = input("Digite o nome do seu novo contato: ")
    contato = {"nome": nome, "favorito": False}
    contatos.append(contato)
    mensagem("Seu novo contato foi salvo!")
    return

def visualizar_contatos(contatos):
    if len(contatos) != 0:
        system("cls")
        print("-----------------")
        print("Lista de contatos")
        print("-----------------")
        for indice, nome in enumerate(contatos):
            status = "★" if nome["favorito"] else "☆"
            nome_contato = nome["nome"]
            print(f"{indice+1}. [{status}] {nome_contato}")
        print("-----------------")
        print("\nENTER para continuar...")
        input()
        return
    else:
        mensagem("Você não tem contatos!")
        return
   

while True:

    system("cls")

    print("Bem vindo à sua agenda!")
    print("---------------------------------")
    print("1. Adicionar um contato")
    print("2. Visualizar lista de contatos")
    print("3. Editar um contato")
    print("4. Salvar um contato como favorito")
    print("5. Visualizar contatos favoritos")
    print("6. Apagar um contato")
    print("7. Sair do programa")
    print("---------------------------------")

    escolha = int(input("Digite uma opção: "))

    if escolha == 1:
        adicionar_contato(contatos)
    elif escolha == 2:
        visualizar_contatos(contatos)

    elif escolha == 7:
        system("cls")
        print("--------------------")
        print("Programa finalizado!")
        print("--------------------")
        break




