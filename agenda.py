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

def valida():
    if len(contatos) == 0:
        mensagem("Você não tem contatos!")
        return True

def adicionar_contato(contatos):
    nome = input("Digite o nome do seu novo contato: ")
    contato = {"nome": nome, "favorito": False}
    contatos.append(contato)
    mensagem("Seu novo contato foi salvo!")
    return

def visualizar_contatos(contatos):
    if valida(): return
    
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

   
def editar_contato(contatos):
    if valida(): return
    
    indice = int(input("Qual contato você deseja alterar? "))
    indice -= 1

    if indice >= 0 and indice < len(contatos):
        novo_nome = input("Qual será o novo nome? ")
        contatos[indice]["nome"] = novo_nome
    else:
        mensagem("Contato inexistente!")
        return

    mensagem("Contato editado com sucesso!")
    return


def salvar_favorito(contatos):
    if valida(): return
    
    indice = int(input("Qual contato você deseja tornar favorito/desfavorito? "))
    indice -= 1

    if indice >= 0 and indice < len(contatos):
        if contatos[indice]["favorito"] == True:
            contatos[indice]["favorito"] = False
            mensagem("Contato desfavoritado!")
        else:
            contatos[indice]["favorito"] = True
            mensagem("Contato salvo como favorito!")
    else:
        mensagem("Contato inexistente!")
        return
    
    return


def visualizar_favoritos(contatos):
    if valida(): return

    system("cls")
    print("------------------------------")
    print("★Lista de contatos favoritos★")
    print("------------------------------")

    for indice, nome in enumerate(contatos):
        if nome["favorito"] == True:
            nome_contato = nome["nome"]
            print(f"{indice+1}. [★] {nome_contato}")

    print("\nENTER para continuar...")
    input()
    return


def apagar_contato(contatos):
    if valida(): return

    indice = int(input("Qual contato deseja apagar? "))
    indice -= 1

    if indice >= 0 and indice < len(contatos):
        contatos.remove(contatos[indice])
    else:
        mensagem("Contato inexistente")
        return

    mensagem("Contato apagado com sucesso!")
    return

while True:

    system("cls")

    print("Bem vindo à sua agenda!")
    print("---------------------------------")
    print("1. Adicionar um contato")
    print("2. Visualizar lista de contatos")
    print("3. Editar um contato")
    print("4. Salvar um contato como favorito/desfavoritar")
    print("5. Visualizar contatos favoritos")
    print("6. Apagar um contato")
    print("0. Sair do programa")
    print("---------------------------------")

    escolha = int(input("Digite uma opção: "))

    if escolha == 1:
        adicionar_contato(contatos)
    elif escolha == 2:
        visualizar_contatos(contatos)
    elif escolha == 3:
        visualizar_contatos(contatos)
        editar_contato(contatos)
    elif escolha == 4:
        visualizar_contatos(contatos)
        salvar_favorito(contatos)
    elif escolha == 5:
        visualizar_favoritos(contatos)
    elif escolha == 6:
        visualizar_contatos(contatos)
        apagar_contato(contatos)
    elif escolha == 0:
        system("cls")
        print("--------------------")
        print("Programa finalizado!")
        print("--------------------")
        break




