tupla = ('Celular', 1999.90, 'CPU', 899.90, 'Caderno', 84.98, 
         'Algodão', 14.20, 'Água', 2.00, 'Perfume', 174.99, 
         'Cookie', 19.90, 'Alface', 6.99, 'Pistache', 77.77)

for pos, merc in enumerate(tupla):
    if isinstance(merc, str):  # nome do produto
        print(f'{merc:.<30}', end='')
    else:  # preço
        print(f'R${merc:>7.2f}')
        

