matriz = []

for l in range(3):
    linha = []
    for c in range(3):
        num = int(input(f'Posição [{l}, {c}]: '))
        linha.append(num)
    matriz.append(linha[:])

for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end = '')
    print()     