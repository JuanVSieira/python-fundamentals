print('{:=^40}'.format('='))
print('{:^40}'.format('\033[1;34mPROGRESSÃO ARITMÉTICA\033[m'))
print('{:=^40}'.format('='))

termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))
c = 0

while c < 10:
    print(f'\033[1;36m{termo}\033[m', end=' \033[1;35m→\033[m ')
    termo += razao
    c += 1

while True:
    resp = input('\nVocê deseja ver mais alguns termos? [S/N] ').strip().upper()
    if resp == 'N':
        break
    elif resp == 'S':
        quant = int(input('Quantos termos deseja ver? '))
        while quant > 0:
            print(f'\033[1;36m{termo}\033[m', end=' \033[1;35m→\033[m ')
            termo += razao
            quant -= 1
    else:
        print('\033[1;31mOpção inválida! Digite apenas S ou N.\033[m')

print('\n\033[1;31mFIM\033[m')
