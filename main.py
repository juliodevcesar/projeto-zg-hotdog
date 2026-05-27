import random

vida_heroi = 5
vida_maxima_heroi = 5
numeros_heroi = 1
inventario = ["Espada Simples", "Sasichinha"]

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

def fase_floresta():
    falar("Hot Dog chega à Floresta do Atendimentus.")
    falar("A floresta é escura, silenciosa e cheia de energia estranha.")
    falar("Sandubinha avisa que Hot Dog precisa encontrar Processsus.")
    falar("Depois de caminhar por um tempo, Hot Dog encontra Processsus caído no chão.")
    falar("Uma criatura aparece entre as árvores.")
    falar("Anti-autorizatus: você não deveria ter vindo aqui.")

def menu():
    print("A Aventura de Hot Dog")
    print("1 - Iniciar Jogo")
    print("2 - Ver inventário")
    print("3 - Sair")

    escolha = input("Escolha uma opção: ")

    return escolha
1
opcao = menu()

if opcao == "1":
    introducao()
    fase_floresta()

elif opcao == "2":
    mostrar_inventario()

elif opcao == "3":
    print("Saindo do jogo")

else:
    print("Opção inválida")



