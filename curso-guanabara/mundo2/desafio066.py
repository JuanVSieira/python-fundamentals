print('\033[1;32m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;35mNÚMERO PROIBIDO (TRUE)\033[m'))
print('\033[1;32m{:=^50}\033[m'.format('='))

c = 0
totsoma = 0

while True:
    num = int(input(f'Digite o {c + 1}° valor (999 para parar): '))
    if num == 999:
        break
    totsoma += num
    c += 1

if c > 0:
    media = totsoma / c
    print(f'\n\033[1;32mForam digitados\033[m \033[1;33m{c}\033[m \033[1;32mnúmeros.\033[m')
    print(f'\033[1;32mSoma total:\033[m \033[1;33m{totsoma}\033[m')
    print(f'\033[1;32mMédia dos valores:\033[m \033[1;33m{media:.2f}\033[m')
else:
    print('\033[1;31mNenhum número válido foi digitado.\033[m')
