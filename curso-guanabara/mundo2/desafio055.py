print('{:=^30}'.format('='))
print('{:^30}'.format('\033[4;35mLENDO PESOS\033[m'))
print('{:=^30}'.format('='))

maior_peso = 0
menor_peso = 0
nome_maior = ''
nome_menor = ''

for c in range(1, 6):
    print(f'\n\033[1;34mPessoa {c}\033[m')
    nome = input('Digite seu nome: ').strip().capitalize()
    peso = float(input(f'Digite seu peso, {nome}: '))

    # Primeira pessoa define os valores iniciais
    if c == 1:
        maior_peso = menor_peso = peso
        nome_maior = nome_menor = nome
    else:
        if peso > maior_peso:
            maior_peso = peso
            nome_maior = nome
        if peso < menor_peso:
            menor_peso = peso
            nome_menor = nome

print('\n' + '=' * 30)
print(f'O(a) com o \033[1;35mmaior\033[m peso foi \033[1;32m{nome_maior}\033[m, com \033[4;31m{maior_peso:.1f} kg\033[m!')
print(f'O(a) com o \033[1;35mmenor\033[m peso foi \033[1;32m{nome_menor}\033[m, com \033[4;31m{menor_peso:.1f} kg\033[m!')
print('=' * 30)


