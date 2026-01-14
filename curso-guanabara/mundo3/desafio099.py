def maior(lista):
    """Descobrir o maior valor de uma lista.
        
    Parâmetro:
        Lista com diversos valores inteiros.

    Retorna:
        Maior valor dentro da lista.

    """
    maior_valor = lista[0]
    for n in lista:
        if n > maior_valor:
            maior_valor = n
    return maior_valor


valores = []

while True:
    valores.append(int(input("Digite um número: ")))
    resp = ''
    while resp not in ("S", "N"):
        resp = str(input('Deseja continuar? [S/N]: ')).strip().upper()
        if resp not in ("S", "N"):
            print('Resposta inválida! Tente novamente.')
    
    if resp == 'N':
        break


print(f'\nValores digitados: {valores}')
print('\n MAIOR VALOR DIGITADO!')
print('=' * 30)
print(f'O maior valor é {maior(valores)}')
print('=' * 30)
