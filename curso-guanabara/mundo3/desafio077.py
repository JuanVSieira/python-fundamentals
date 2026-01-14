only = ('Aulas', 'Livros', 'Multa', 'Pessoas', 'Carros',
        'Leilao', 'Teclado', 'Trofeu', 'Cachorro', 'Uva',
        'Macaco', 'Zebra', 'Gorila', 'Girafa', 'Gato')

for palavra in only:
    print(f'\n{palavra}: ', end='')
    
    for letra in palavra.lower():  
        if letra in 'aeiou':
            print(letra, end=' ')
