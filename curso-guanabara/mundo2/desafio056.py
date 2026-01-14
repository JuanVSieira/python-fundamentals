import time

print('\033[1;35m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[1;36m👥 ANÁLISE DE GRUPO 👥\033[m'))
print('\033[1;35m{:=^50}\033[m'.format('='))

tot_idade = 0
low_women = 0
old_man = ''
age_man = 0

for c in range(1, 5):
    print(f'\n\033[1;34mPessoa {c}\033[m')
    nome = str(input('Digite seu nome: ')).strip().capitalize()
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Digite seu sexo [M/F]: ')).strip().upper()

    tot_idade += idade

    # Identifica o homem mais velho
    if sexo == 'M':
        if age_man == 0 or idade > age_man:
            age_man = idade
            old_man = nome

    # Conta mulheres com menos de 20 anos
    if sexo == 'F' and idade < 20:
        low_women += 1


print('\n\033[1;33m📊 Analisando dados...\033[m')
time.sleep(1.5)

# Média das idades
media = tot_idade / 4


print('\n' + '\033[1;35m=\033[m' * 50)
print(f'📈 A média de idade do grupo é \033[1;33m{media:.1f}\033[m anos.')

if old_man:
    print(f'👨‍🦳 O homem mais velho é \033[1;32m{old_man}\033[m com \033[1;36m{age_man}\033[m anos.')
else:
    print('⚠️ Nenhum homem foi cadastrado.')

print(f'👩 Há \033[1;35m{low_women}\033[m mulher(es) com menos de 20 anos.')
print('\033[1;35m=\033[m' * 50)

time.sleep(1)

