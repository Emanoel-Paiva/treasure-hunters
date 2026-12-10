import os, time


def limpa_tela():
    if os.name == "posix":
        os.system("clear")
    else:
        os.system("cls")         

def cabecalho():
    print("="*60)
    print("="*16, "Treasure Hunters RPG - v0.1","="*15)
    print("="*60)

def tempo(segundos=3):
        time.sleep(segundos)

def valida_escolha(opcao, primeiro, ultimo):
    while not opcao.isdigit() or int(opcao)>ultimo or int(opcao)<primeiro:
        opcao = input("Escolha direito aventureiro! Sua escolha: ")
    return opcao