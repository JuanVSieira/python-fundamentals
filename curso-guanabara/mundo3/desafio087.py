
matriz = []
totpar = 0
coluna3 = 0

for l in range(3):
    linha = []
    for c in range(3):
        num = int(input(f'Digite um valor na posição [{l}, {c}]: '))
        linha.append(num)
    matriz.append(linha[:])
    
for linha in matriz:
    for v in linha:
        if v % 2 == 0:
            totpar += v

maior = matriz[1][0]
for v in matriz[1]:
    if v > maior:
        maior = v

for l in range(3):
    coluna3 += matriz[l][2]
    
for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end ='')
    print()

print(f'Soma de todos os valores pares: {totpar}')
print(f'Soma dos valores da 3° coluna: {coluna3}')
print(f'Maior valor da segunda linha: {maior}')