from time import sleep

print('\033[1;34m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;33mSequência de Fibonacci\033[m'))
print('\033[1;34m{:=^50}\033[m'.format('='))


n1 = 0
n2 = 1
c = 0

n = int(input('Quantos termos deseja mostrar? '))

print('\033[1;36m')
while c < n:
    print(f'{n1} → ', end='', flush=True)
    sleep(0.4)
    aux = n1 + n2
    n1 = n2
    n2 = aux
    c += 1


while True:
    resp = str(input('\n\033[1;35mDeseja ver mais termos? [S/N] \033[m')).upper().strip()
    if resp == 'N':
        break
    elif resp == 'S':
        quant = int(input('Quantidade de termos adicionais: '))
        for _ in range(quant):
            print(f'\033[1;33m{n1} → \033[m', end='', flush=True)
            sleep(0.4)
            aux = n1 + n2
            n1 = n2
            n2 = aux
            c += 1
    else:
        print('\033[1;31mOpção inválida! Digite apenas S ou N.\033[m')

print('\n\033[1;32mFIM da sequência!\033[m')
print(f'\n\033[1;33mQuantidade total de termos exibidas {c}. \033[m')
