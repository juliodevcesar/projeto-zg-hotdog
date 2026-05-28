import random

vida_heroi = 15
vida_maxima_heroi = 15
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

def batalha(vida_heroi, nome_monstro, vida_monstro):
    venceu = False
    worm_desenterrado = False

    while vida_monstro > 0 and vida_heroi > 0:
        print("Sua vida:", vida_heroi)
        print("Vida de", nome_monstro + ":", vida_monstro)

        if nome_monstro == "Worm da Transmissão" and "Bomba Mágica" in inventario:
            escolha = input("1- Atacar  2- Fugir  3- Usar Bomba Mágica: ")
        else:
            escolha = input("1- Atacar  2- Fugir: ")

        if escolha == "1":
            if nome_monstro == "Worm da Transmissão" and worm_desenterrado == False:
                print("O Worm está enterrado. Use a Bomba Mágica primeiro.")
                continue
            
            if nome_monstro == "Glózium" and "Espada ZG" in inventario:
                dano = random.randint(8, 15)
            else:
                dano = random.randint(1, 3)

            vida_monstro -= dano

            print("Você causou", dano, "de dano")

        elif escolha == "2":
            print("Você fugiu")
            vida_heroi = 0
            return vida_heroi, False

        elif escolha == "3":
            if nome_monstro == "Worm da Transmissão" and "Bomba Mágica" in inventario:
                print("Hot Dog usou a Bomba Mágica.")
                print("O Worm foi tirado do chão e agora pode receber dano.")
                worm_desenterrado = True
                inventario.remove("Bomba Mágica")
            else:
                print("Você não pode usar a Bomba Mágica agora")
                continue

        else:
            print("Escolha inválida")
            continue

        if vida_monstro > 0:
            if nome_monstro == "Glózium":
                dano_monstro = random.randint(2, 4)
            else:
                dano_monstro = random.randint(1, 2)

            vida_heroi -= dano_monstro

            print(nome_monstro, "causou", dano_monstro, "de dano")

    if vida_monstro <= 0:
        print("Você venceu a batalha")
        venceu = True
        vida_heroi = vida_heroi + 5
        print("Você recuperou 5 de vida")
    else:
        print("Você perdeu a batalha")

    return vida_heroi, venceu

def fase_floresta(vida_heroi):
    falar("Hot Dog chega à Floresta do Atendimentus.")
    falar("A floresta é escura, silenciosa e cheia de energia estranha.")
    falar("Sandubinha avisa que Hot Dog precisa encontrar Processsus.")
    falar("Depois de caminhar por um tempo, Hot Dog encontra Processsus caído no chão.")
    falar("Uma criatura aparece entre as árvores.")
    falar("Anti-autorizatus: você não deveria ter vindo aqui.")

    vida_heroi, venceu = batalha(vida_heroi, "Anti-autorizatus", 4)

    if venceu:
        falar("Após a batalha, Hot Dog encontra o Guia de Atendimento.")
        inventario.append("Guia de Atendimento")
        falar("Guia de Atendimento foi adicionado ao inventario.")

    return vida_heroi

def fase_cavernas(vida_heroi):
    falar("Hot Dog chega às Cavernas de Faturamentus.")
    falar("A caverna é escura e possui três portas antigas.")
    falar("Uma inscrição aparece na parede.")

    print("Enigma:")
    print("Do enfermo vem o início, do registro o meio, do pagamento o fim.")
    print("Qual é esse ciclo?")
    print("A - O Ciclum Receitatus Hospitalis")
    print("B - O Rito dos Curandeiros Eternos")
    print("C - A Roda da Vida e da Cura")

    resposta = input("Escolha A, B ou C: ")

    vida_chefe = 6

    if resposta == "A" or resposta == "a":
        falar("A porta correta se abre.")

    elif resposta == "B" or resposta == "b":
        falar("Você caiu em uma armadilha e perdeu 2 de vida.")
        vida_heroi = vida_heroi - 2

    elif resposta == "C" or resposta == "c":
        falar("A porta se abre, mas uma energia fortalece o próximo inimigo.")
        vida_chefe = vida_chefe + 4

    else:
        falar("Você ficou confuso e perdeu tempo dentro da caverna.")

    if "Salsichinha" in inventario:

        escolha_portal = input("Salsichinha encontrou uma passagem secreta. Deseja entrar? S/N: ")

        if escolha_portal == "S" or escolha_portal == "s":

            falar("Hot Dog entra no portal secreto.")
            falar("O portal leva direto para a Vila da Transmissão.")

            return vida_heroi

    falar("No fundo da caverna, surge Glózium Administratus.")
    falar("Glózium Administratus: você chegou longe, mas sua jornada termina aqui.")

    vida_heroi, venceu = batalha(vida_heroi, "Glózium Administratus", vida_chefe)

    if venceu:

        falar("Hot Dog venceu Glózium Administratus.")
        falar("Você recebeu o artefato Faturamentus.")
        inventario.append("Faturamentus")

    return vida_heroi

def fase_vila(vida_heroi):
    falar("Hot Dog chega à Vila da Transmissão.")
    falar("Os moradores parecem assustados e cansados.")
    falar("Uma criatura gigantesca está enterrada sob a vila.")
    falar("Os moradores entregam uma Bomba Mágica para Hot Dog.")

    inventario.append("Bomba Mágica")

    falar("O chão começa a tremer.")
    falar("Worm da Transmissão surge das profundezas.")

    vida_heroi, venceu = batalha(vida_heroi, "Worm da Transmissão", 12)

    if venceu:
        falar("O monstro foi derrotado.")
        falar("Você recebeu o artefato Azah Transmissão.")

        inventario.append("Azah Transmissão")

    return vida_heroi

def fase_torre(vida_heroi):
    falar("Hot Dog chega à Torre de Contas a Receber.")
    falar("A torre é alta, fria e cheia de energia sombria.")
    falar("No topo da torre, uma estátua parecida com Sandubinha começa a se mover.")
    falar("Sandubinha Reverse aparece diante de Hot Dog.")
    falar("Sandubinha Reverse: você chegou longe, mas não passará daqui.")

    vida_heroi, venceu = batalha(vida_heroi, "Sandubinha Reverse", 20)

    if venceu:
        falar("Sandubinha Reverse foi derrotado.")
        falar("Você recebeu o Colar da Estátua Sagrada.")
        
        inventario.append("Colar da Estátua Sagrada")

    return vida_heroi

def forjar_espada():

    print(inventario)

    if "Guia de Atendimento" in inventario and "Faturamentus" in inventario and "Azah Transmissão" in inventario and "Colar da Estátua Sagrada" in inventario:
        falar("Hot Dog retorna para Hospitalis com todos os artefatos.")
        falar("Os ferreiros unem os itens e criam a Espada ZG.")
        
        inventario.append("Espada ZG")
        
        falar("Espada ZG foi adicionada ao inventario.")
    else:
        falar("Hot Dog ainda não possui todos os artefatos para criar a Espada ZG.")

def batalha_final(vida_heroi):
    falar("Hot Dog chega diante do trono de Glózium.")
    falar("Glózium observa o herói em silêncio.")
    falar("Glózium: então você conseguiu chegar até aqui.")
    falar("Hot Dog segura sua espada e se prepara para a última batalha.")

    if "Espada ZG" in inventario:
        falar("A Espada ZG começa a brilhar.")
        vida_heroi, venceu = batalha(vida_heroi, "Glózium", 30)
    else:
        falar("Hot Dog enfrenta Glózium sem a Espada ZG.")
        vida_heroi, venceu = batalha(vida_heroi, "Glózium", 50)

    if venceu:
        falar("Glózium foi derrotado.")

        if "Espada ZG" in inventario:
            falar("A Espada ZG libera seu poder e cura a mãe de Hot Dog.")
            falar("A paz retorna ao mundo.")
            falar("Final A: vitória completa.")
        else:
            falar("Mesmo derrotando Glózium, Hot Dog não consegue salvar sua mãe.")
            falar("O mundo sobrevive, mas a vitória tem um preço.")
            falar("Final B: vitória triste.")
    else:
        falar("Glózium venceu a batalha final.")
        falar("O mundo foi destruído.")
        falar("Final C: derrota.")

    return vida_heroi

def game_over():
    falar("Hot Dog caiu em batalha.")
    falar("Glózium continua espalhando destruição pelo mundo.")
    falar("Fim de jogo.")

def menu():
    print("A Aventura de Hot Dog")
    print("1 - Iniciar Jogo")
    print("2 - Ver inventário")
    print("3 - Sair")

    escolha = input("Escolha uma opção: ")

    return escolha

opcao = menu()

def jogar():
    
    vida_heroi = 15

    if opcao == "1":

        introducao()

        vida_heroi = fase_floresta(vida_heroi)

        if vida_heroi <= 0:
            game_over()

        else:
            vida_heroi = fase_cavernas(vida_heroi)

            if vida_heroi <= 0:
                game_over()
        
            else:
                vida_heroi = fase_vila(vida_heroi)

                if vida_heroi <= 0:
                    game_over()

                else:
                    vida_heroi = fase_torre(vida_heroi)

                    if vida_heroi <= 0:
                        game_over()
                    else:
                        forjar_espada()
                        mostrar_inventario()
                        vida_heroi = batalha_final(vida_heroi)
    
    elif opcao == "2":
        mostrar_inventario()

    elif opcao == "3":
        print("Saindo do jogo")

    else:
        print("Opção inválida")

jogar()

repetir = input("Deseja jogar novamente? S/N: ")

if repetir == "S" or repetir == "s":

    jogar()
