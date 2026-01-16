def media(*args):
    if len(args) == 0:
        return 'Nenhuma nota foi informada.'

    soma = 0
    for valor in args:
        soma += valor

    return soma / len(args)


print(media(7, 8, 9))
print(media(10, 5))
print(media())
