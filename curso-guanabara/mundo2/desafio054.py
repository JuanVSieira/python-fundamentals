import datetime

print('{:=^30}'.format('='))
print('{:^30}'.format('\033[1;36mVERIFICADOR DE MAIORIDADE\033[m'))
print('{:=^30}'.format('='))

ano_atual = datetime.date.today().year

tot_maior = 0
tot_menor = 0

for c in range(1, 8):
    print(f'\n\033[1;33mPessoa {c}\033[m')
    nome = input('Digite seu nome: ').strip().capitalize()
    ano = int(input(f'Digite o ano do seu nascimento, {nome}: '))

    idade = ano_atual - ano

    if 0 < idade < 110:
        if idade >= 18:
            tot_maior += 1
            print(f'{nome} tem {idade} anos → \033[1;32mMAIOR de idade\033[m.')
        else:
            tot_menor += 1
            print(f'{nome} tem {idade} anos → \033[1;31mMENOR de idade\033[m.')
    else:
        print('\033[1;31mAno de nascimento inválido!\033[m')

print('\n' + '=' * 30)
print(f'\033[1;32m{tot_maior}\033[m pessoa(s) já atingiram a maioridade.')
print(f'\033[1;33m{tot_menor}\033[m pessoa(s) ainda não atingiram a maioridade.')
print('=' * 30)


