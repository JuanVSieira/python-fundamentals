lista = []

for c in range(7):
    num = int(input(f'{c + 1}° valor:  '))
    lista.append(num)

pares = []
impar = []

for v in lista:
    if v % 2 == 0:
        pares.append(v)
    else:
        impar.append(v)

pares.sort()
impar.sort()

unica_list = []
unica_list.append(pares[:])
unica_list.append(impar[:])

print(f'Pares: {unica_list[0]} Ímpares: {unica_list[1]}')

print(f'\nLista completa: {unica_list}')