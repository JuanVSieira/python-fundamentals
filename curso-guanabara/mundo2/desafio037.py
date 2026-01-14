print('-' * 25)
print('BASE DE CONVERSÃO')
print('-' * 25)

num = int(input('Digite o número que deseja converter: '))

print('''Escolha uma das bases para conversão:
[ 1 ] converter para BINÁRIO
[ 2 ] converter para OCTAL
[ 3 ] converter para HEXADECIMAL''')

opcao = int(input('Sua opção: '))

match opcao:
    case 1:
        print(f'{num} convertido para BINÁRIO é {bin(num)[2:]}')
    case 2:
        print(f'{num} convertido para OCTAL é {oct(num)[2:]}')
    case 3:
        print(f'{num} convertido para HEXADECIMAL é {hex(num)[2:].upper()}')
    case _:
        print('Opção inválida! Tente novamente.')
