from time import sleep

print('\033[1;32m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[1;35mCÁLCULO DE FATORIAL (while)\033[m'))
print('\033[1;32m{:=^50}\033[m'.format('='))

num = int(input('\nDigite um número inteiro: '))
print(f'\n\033[1;34mCalculando {num}! ...\033[m')
sleep(0.5)

c = num
fatorial = 1

print('\033[1;33m', end='')

while c > 0:
    print(f'{c}', end=' ')
    print('x ' if c > 1 else '= ', end='')
    fatorial *= c
    c -= 1

print(f'\033[1;32m{fatorial}\033[m')

#import math
#from time import sleep

#print('\033[1;32m{:=^50}\033[m'.format('='))
#print('{:^50}'.format('\033[1;35mCÁLCULO DE FATORIAL\033[m'))
#print('\033[1;32m{:=^50}\033[m'.format('='))

#num = int(input('\nDigite um número inteiro: '))
#print(f'\n\033[1;34mCalculando {num}! ...\033[m')
#sleep(0.5)

#print('\033[1;33m', end='')
#for c in range(num, 0, -1):
#    print(f'{c}', end=' ')
#    print('x ' if c > 1 else '= ', end='')

#fatorial = math.factorial(num)
#print(f'\033[1;32m{fatorial}\033[m')

