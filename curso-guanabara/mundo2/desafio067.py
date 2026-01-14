from time import sleep

print('\033[1;32m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;33mTABUADA PERSONALIZADA\033[m'))
print('\033[1;32m{:=^50}\033[m'.format('='))

while True:
    num = int(input('\nDigite um número para ver sua tabuada (negativo encerra): '))
    if num < 0:
        print('\n\033[1;31mNúmero negativo detectado.\033[m')
        sleep(0.5)
        print('Encerrando programa...')
        sleep(1)
        break
    elif num == 0:
        print('\033[1;33mTabuada do zero é sempre 0!\033[m')
    else:
        print('\033[1;34m-\033[m' * 25)
        for c in range(1, 11):
            sleep(0.25)
            print(f'\033[1;36m{num}\033[m X \033[1;33m{c}\033[m = \033[1;32m{num * c}\033[m')
        print('\033[1;34m-\033[m' * 25)
        sleep(0.5)


        
        



