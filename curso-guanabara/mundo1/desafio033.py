n1 = int(input('Digite o 1° valor: '))
n2 = int(input('Digite o 2° valor: '))
n3 = int(input('Digite o 3° valor: '))

if n1 >= n2 and n1 >= n3:
    print(f'O maior valor é {n1}')
elif n2 >= n1 and n2 >= n3:
    print(f'O maior valor é {n2}')
else:
    print(f'O maior valor é {n3}')

if n1 <= n2 and n1 <= n3:
    print(f'O menor valor é {n1}')
elif n2 <= n1  and n2 <= n3:
    print(f'O menor valor é {n2}')
else:
    print(f'O menor valor é {n3}')

# maior = max(n1, n2, n3)
# menor = min(n1, n2, n3)
# print(f'O maior valor é {maior}')
# print(f'O menor valor é {menor}')
