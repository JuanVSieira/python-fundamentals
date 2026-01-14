from time import sleep

print('\033[1;32m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;35mSOMA DE VALORES!\033[m'))
print('\033[1;32m{:=^50}\033[m'.format('='))

c = ''
n1 = float(input('Digite o 1° valor: '))
n2 = float(input('Digite o 2° valor: '))

while c != '5':
    print('''\n\033[1;36mMENU DE OPÇÕES:\033[m
    [1] SOMAR
    [2] MULTIPLICAR
    [3] MAIOR
    [4] NOVOS NÚMEROS
    [5] SAIR DO PROGRAMA''')
    
    c = input('Escolha uma opção: ').strip()

    if c == '1':
        totsoma = n1 + n2
        print(f'\n\033[1;33m{n1} + {n2} = {totsoma}\033[m')
    elif c == '2':
        totmulti = n1 * n2
        print(f'\n\033[1;33m{n1} x {n2} = {totmulti}\033[m')
    elif c == '3':
        if n1 > n2:
            print(f'\n\033[1;33mO maior valor é {n1}\033[m')
        elif n2 > n1:
            print(f'\n\033[1;33mO maior valor é {n2}\033[m')
        else:
            print('\n\033[1;33mOs valores são iguais.\033[m')
    elif c == '4':
        print('\n' + '-' * 50)
        print('{:^50}'.format('\033[1;34mDIGITE NOVOS VALORES!\033[m'))
        print('-' * 50)
        n1 = float(input('\nDigite o 1° valor: '))
        n2 = float(input('Digite o 2° valor: '))
    elif c == '5':
        print('\n' + '-' * 50)
        sleep(0.5)
        print('\033[1;32mFinalizando programa... Obrigado pelo uso!\033[m')
        sleep(1)
        print('-' * 50)
    else:
        print('\n' + '-' * 50)
        sleep(0.5)
        print('\033[1;31mOpção inexistente! Tente novamente.\033[m')
        sleep(0.5)
        print('-' * 50)
