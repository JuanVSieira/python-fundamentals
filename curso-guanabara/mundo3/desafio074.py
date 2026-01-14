from random import randint

num = ()

for c in range(5):
    n = randint(1,10)
    num += (n,)

    if c == 0:
        menor = n
        maior = n
    else:
        if n < menor:
            menor = n
        if n > maior:
            maior = n


print(f'Números sorteados: {num}')
print(f'Maior valor: {maior}')
print(f'Menor valor: {menor}')

 
