num = ()
pares = ()
tot9 = 0

for c in range(4):
    value = int(input('Digite um valor: '))
    num += (value, )

    if value % 2 == 0:
        pares += (value, )

    if value == 9:
        tot9 += 1

print(f'\nTotal de vezes que o número 9 foi digitado: {tot9}')

print('\nPosição do primeiro valor igual a 3: ', end ='')
if 3 in num:
    print(num.index(3) + 1)
else:
    print('O valor 3 não foi digitado.')

print(f'\nOs números pares digitados foram: {pares} ')

