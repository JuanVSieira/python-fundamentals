import random
import time

verde = '\033[1;32m'
amarelo = '\033[1;33m'
azul = '\033[1;34m'
reset = '\033[m'

print(azul + '=' * 40)
print(f'{verde}{"MEGA SENA":^40}')
print(azul + '=' * 40 + reset)

cartela = []
num = int(input('Quantidade de jogos a ser gerado: '))

print()
for c in range(num):
    lista = []

    while len(lista) < 6:
        rand = random.randint(1, 60)
        if rand not in lista:
            lista.append(rand)

    lista.sort()
    cartela.append(lista[:])

    print(f'{amarelo}{c + 1}° Cartela:{reset} {lista}')
    time.sleep(0.3)

print(azul + '=' * 40 + reset)
