def contador(a, b, c):
    """Calcula uma contagem crescente ou decrescente.

    Parâmetro:
         a (int): Início 
         b (int): Fim
         c (int): Passo

    Retorna: 
            None: A função apenas imprime o resultado na tela.
    """

    if c == 0:
        c = 1
    c = abs(c)

    print(f'Contando de {a} até {b} de {c} em {c}:')

    if a < b:  # crescente
        for i in range(a, b + 1, c):
            print(f'{i} -> ', end='')
    else:  # decrescente
        for i in range(a, b - 1, -c):
            print(f'{i} -> ', end='')

    print('FIM\n')


contador(1, 10, 1)
contador(10, 0, 2)

a = int(input('Início: '))
b = int(input('Fim: '))
c = int(input('Passo: '))

contador(a, b, c)
