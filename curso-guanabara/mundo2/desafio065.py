from time import sleep

print('\033[1;34m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[1;33m🔢 MAIOR E MENOR VALOR 🔢\033[m'))
print('\033[1;34m{:=^50}\033[m'.format('='))

c = 0
totnum = 0

while True:
    num = int(input('\033[1;36mDigite um valor inteiro:\033[m '))
    c += 1
    totnum += num

    if c == 1:
        upper = lower = num
    else:
        if num > upper:
            upper = num
        if num < lower:
            lower = num

    resp = input('\033[1;33mVocê deseja continuar? [S/N]: \033[m').strip().upper()
    while resp not in ('S', 'N'):
        print('\033[1;31mResposta inválida! Digite apenas S ou N.\033[m')
        resp = input('\033[1;33mVocê deseja continuar? [S/N]: \033[m').strip().upper()

    if resp == 'N':
        print('\n\033[1;31mEncerrando programa', end='')
        for i in range(3):
            sleep(0.5)
            print('.', end='', flush=True)
        print('\033[m\n')
        break

media = totnum / c

sleep(0.5)
print('\033[1;32m{:=^50}\033[m'.format('='))
print(f'\033[1;36mMédia dos valores digitados:\033[m \033[1;32m{media}\033[m')
print(f'\033[1;36mMenor valor digitado:\033[m \033[1;32m{lower}\033[m')
print(f'\033[1;36mMaior valor digitado:\033[m \033[1;32m{upper}\033[m')
print('\033[1;32m{:=^50}\033[m'.format('='))
