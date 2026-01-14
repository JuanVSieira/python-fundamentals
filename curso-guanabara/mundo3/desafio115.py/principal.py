from package import modulo
from time import sleep

azul = '\033[1;34m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
vermelho = '\033[1;31m'
reset = '\033[m'

while True:
    print('{:=^50}'.format('='))
    print('{:^50}'.format('CADASTRAR PESSOAS'))
    print('{:=^50}'.format('='), end = '')
    print(f'''
{amarelo}1{reset} - {azul}Ver pessoas cadastradas{reset}
{amarelo}2{reset} - {azul}Cadastrar nova pessoa  {reset}
{amarelo}3{reset} - {azul}Sair do sistema        {reset}
''', end = '')
    print('{:=^50}'.format('='))
    resp = input(f'{amarelo}Sua opção:{reset} ').strip()

    if resp == '1':
        modulo.ver_pessoas()

    elif resp == '2':
        print('{:=^50}'.format('='))
        print('{:^50}'.format('NOVO CADASTRO'))
        print('{:=^50}'.format('='))
        nome = str(input('Nome: '))
        idade = modulo.leiaint('Idade: ')
        modulo.cadastrar_pessoas(nome, idade)

    elif resp == '3':
        print('\n{:=^50}'.format('='))
        print('\n{:^50}'.format('Encerrando programa...'.upper()))
        sleep(0.5)
        print('{:^50}'.format('Obrigado pela utilização!'.upper()))
        sleep(0.3)
        print('\n{:=^50}'.format('='))
        break
    else:
        print(f'\n{vermelho}Opção ínvalida! Tente novamente.{reset}')