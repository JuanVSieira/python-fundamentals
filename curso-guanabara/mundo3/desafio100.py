from random import randint

def sorteia(num):
    """Gera 5 números aleatórios entre 0 e 50 e adiciona à lista fornecida.

    Parâmetro:
        num (list): Lista a ser preenchida com os números gerados.

    Retorna:
        None
    """
    for _ in range(5):
        num.append(randint(0, 50))


def somapar(lista):
    """Soma todos os valores pares existentes na lista fornecida.

    Parâmetro:
        lista (list): Lista contendo valores inteiros.

    Retorna:
        int: Soma de todos os números pares da lista.
    """
    totpar = 0
    for n in lista:
        if n % 2 == 0:
            totpar += n
    return totpar


numeros = []
sorteia(numeros)
print(f'Os números sorteados foram {numeros}')

totpar = somapar(numeros)
print(f'Soma dos pares: {totpar}')

help(sorteia)
help(somapar)