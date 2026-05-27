import random

vida_heroi = 5
vida_maxima_heroi = 5
numeros_heroi = 1
inventario = ["Espada Simples", "Salsichinha"]

def pausar():
    input("Pressione ENTER para continuar...")

def falar(texto):
    print(texto)
    pausar()

def mostrar_inventario():
    print("Inventário:")

    for item in inventario:
        print(item)

    pausar()

def introducao():
    falar("Surgindo de um ponto além do horizonte, um ruído estrondoso ecoou pelo mundo.")
    falar("Uma voz semelhante a um trovão atingiu todos os reinos.")
    falar("Glózium: Contemplem seu novo mestre, Glózium.")
    falar("Uma neblina tomou o mundo, causando doenças, mutações e destruição.")
    falar("Na província de Hospitalis, Hot Dog recebeu uma missão.")
    falar("Para derrotar Glózium, ele precisaria reunir artefatos sagrados.")

def batalha(vida_heroi):
    vida_monstro = 4

    while vida_monstro > 0 and vida_heroi > 0:
        print("Sua vida:", vida_heroi)
        print("Vida do monstro:", vida_monstro)

        escolha = input("1- Atacar  2- Fugir: ")

        if escolha == "1":
            dano = random.randint(1, 3)
            vida_monstro -= dano

            print("Você causou", dano, "de dano")

            dano_monstro = random.randint(1, 2)
            vida_heroi -= dano_monstro

            print("O monstro causou", dano_monstro, "de dano")

        elif escolha == "2":
            print("Você fugiu")
            return vida_heroi

        else:
            print("Escolha inválida")

    if vida_monstro <= 0:
        print("Você venceu a batalha")
    else:
        print("Você perdeu a batalha")

    return vida_heroi

def fase_floresta(vida_heroi):
    falar("Hot Dog chega à Floresta do Atendimentus.")
    falar("A floresta é escura, silenciosa e cheia de energia estranha.")
    falar("Sandubinha avisa que Hot Dog precisa encontrar Processsus.")
    falar("Depois de caminhar por um tempo, Hot Dog encontra Processsus caído no chão.")
    falar("Uma criatura aparece entre as árvores.")
    falar("Anti-autorizatus: você não deveria ter vindo aqui.")

    vida_heroi = batalha(vida_heroi)

    if vida_heroi >0:
        falar("Após a batalha, Hot Dog encontra o Guia de Atendimento.")
        inventario.append("Guia de Atendimento")
        falar("Guia de Atendimento foi adicionado ao inventario.")

    return vida_heroi

def menu():
    print("A Aventura de Hot Dog")
    print("1 - Iniciar Jogo")
    print("2 - Ver inventário")
    print("3 - Sair")

    escolha = input("Escolha uma opção: ")

    return escolha

opcao = menu()

if opcao == "1":
    introducao()
    vida_heroi = fase_floresta(vida_heroi)

elif opcao == "2":
    mostrar_inventario()

elif opcao == "3":
    print("Saindo do jogo")

else:
    print("Opção inválida")