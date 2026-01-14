def leiaint(msg):
    """
    Lê um valor digitado pelo usuário e verifica se é inteiro.
    Enquanto não for inteiro, exibe uma mensagem de erro.

    Parâmetro:
        msg (str): Texto a ser exibido na entrada.

    Retorna:
        int: Um número inteiro válido.
    """
    while True:
        valor = input(msg)
        try:
            return int(valor)
        except ValueError:
            print('\033[31mErro! Digite um valor inteiro válido.\033[m')


n = leiaint('Digite um número: ')
print(f'Valor digitado: {n}.')
