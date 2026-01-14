print('{:=^40}'.format('='))
print('{:^40}'.format('\033[1;34mPROGRESSÃO ARITMÉTICA\033[m'))
print('{:=^40}'.format('='))

c = 0

termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))

while c < 10:
    print(f'\033[1;36m{termo}\033[m', end=' \033[1;35m→\033[m ')
    termo += razao
    c += 1
print('\033[1;31mFIM\033[m')