def area(a, b):
    """Calcula a área de um terreno retangular.

    Parâmetros:
        a (float): Largura do terreno.
        b (float): Comprimento do terreno.

    Retorna:
        Float: Área em metros quadrados.
    """


    return a * b


print('{:=^50}'.format('='))
print('{:^50}'.format('DIMENSÃO DO TERRENO'))
print('{:=^50}'.format('='))

l = float(input('\nLargura do terreno: '))
c = float(input('Comprimento do terreno: '))
print('=' * 30)

resultado = area(l, c)
print(f'A área do terreno é {resultado}m².')