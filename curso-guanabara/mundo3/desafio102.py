from time import sleep

def factorial(num=1, show='N'):
    """

    Calcular o fatorial de um número.

    Parâmetros:
            num  (int): Número a ser calculado.
            show (str): 'S' para mostrar o passo a passo,
                        'N' para exibir apenas o resultado.

    return:
           int: Valor do fatorial calculado.
    """

    f = 1
    if show == 'S':
        print(f'Calculando {num}! = ', end='', flush=True)

    for c in range(num, 0, -1):
        if show == 'S':
            print(f'{c}', end=' ', flush=True)
            sleep(0.3)
            if c > 1:
                print('x', end=' ', flush=True)
            else:
                print('= ', end='', flush=True)
        f *= c
        
    return f 


fatorial = int(input('Calcular fatorial do número: '))
resp = str(input('Mostrar cálculos do fatorial? [S/N]: ')).strip().upper()

resultado = factorial(fatorial, resp)

if resp == 'N':
    print(f'\nOptou por não mostrar o passo a passo.')
else:
    print(resultado)
    print(f'\nOptou por mostrar o passo a passo.')

print(f'O Valor do fatorial de {fatorial} é {resultado}')
