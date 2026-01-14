def escreva(txt):
    """Exibe uma frase centralizada com formatação.

    Parâmetros:
        txt (str): Frase que será exibida formatada.

    Retorna:
        None
    """

    largura = len(txt) + 10
    print('=' * largura)
    print(txt.center(largura))
    print('=' * largura)


frase = input('Digite uma frase: ')
escreva(frase)
