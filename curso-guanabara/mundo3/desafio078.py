lista = []

for c in range(5):
    num = int(input('Digite um número: '))
    lista.append(num)

    if c == 0:
        maior = menor = num

    if num > maior:
        maior = num
    if num < menor:
        menor = num

posicoes_maior = []
posicoes_menor = []

for i, v in enumerate(lista):
    if v == maior:
        posicoes_maior.append(i + 1)
    if v == menor:
        posicoes_menor.append(i + 1)

print(lista)
print(f'O maior valor foi {maior} nas posições {posicoes_maior}')
print(f'O menor valor foi {menor} nas posições {posicoes_menor}')
