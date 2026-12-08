import util, classes





def main():
    util.limpa_tela
    util.cabecalho()
    print("Bem-vindo ao Treasure Hunters RPG!")
    print("\nSelecione uma das opções abaixo para começar a jogar:")
    print("1 - Criar uma nova história")
    print("2 - Continuar ")
    print("0 - Sair\n")
    opcao = util.valida_escolha(input("Sua escolha: "), 0, 2)
        
    if int(opcao) == 1:
        print("Em breve")
        util.tempo()
    elif int(opcao) == 2:
        print("Em breve")
        util.tempo()
    elif int(opcao) == 0:
        print("Até breve, aventureiro!")
        util.tempo()
        return

main()