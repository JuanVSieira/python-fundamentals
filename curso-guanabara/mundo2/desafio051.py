print('{:=^40}'.format('='))
print('{:^40}'.format('\033[1;34mPROGRESSÃO ARITMÉTICA\033[m'))
print('{:=^40}'.format('='))

termo = int(input('\033[1;33mDigite o primeiro termo:\033[m '))
razao = int(input('\033[1;33mDigite qual será a razão dessa PA:\033[m '))

print('\n\033[1;35mOs 10 primeiros termos são:\033[m')

for c in range(10):
    print(f'\033[1;36m{termo}\033[m', end=' \033[1;35m→\033[m ')
    termo += razao

print('\033[1;32mACABOU!\033[m')
