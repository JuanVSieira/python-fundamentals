tupla = ('Celular', 1999.90, 'CPU', 899.90, 'Caderno', 84.98, 
         'Algodão', 14.20, 'Água', 2.00, 'Perfume', 174.99, 
         'Cookie', 19.90, 'Alface', 6.99, 'Pistache', 77.77)

for i in range(0, len(tupla), 2):
    produto = tupla[i]
    preco = tupla[i + 1]
    print(f'{produto:.<30}R${preco:>7.2f}')