# Cores de fundo
red = '\033[41m'
green = '\033[42m'
blue = '\033[44m'
yellow = '\033[43m'
reset = '\033[m'

def titulo(msg, cor=reset):
    """Cria um título com barra colorida de fundo."""
    tam = len(msg) + 4
    print(f"{cor}{'~' * tam}{reset}")
    print(f"{cor}  {msg}  {reset}")
    print(f"{cor}{'~' * tam}{reset}")

def manual(com):
    """Mostra a ajuda do Python com formatação colorida."""
    titulo("Acessando o manual do comando '" + com + "'", blue)
    print(reset, end='')
    help(com)


while True:
    titulo("SISTEMA DE AJUDA PyHELP", green)

    comando = str(input("Função ou Biblioteca > ")).strip().lower()

    if comando == "fim":
        titulo("ATÉ LOGO!", red)
        break

    manual(comando)
