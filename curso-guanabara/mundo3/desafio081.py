lista = []
tot5 = 0

while True:
    num = int(input('Digite um valor inteiro:'))
    lista.append(num)

    if num == 5:
        tot5 += 1

    resp = str(input('Deseja continuar? [S/N]: ')).strip().upper()
    while resp not in ('S', 'N'):
        print('Resposta invalída! Tente novamente.')
        resp = str(input('Deseja continuar? [S/N]: ')).strip().upper()

    if resp == 'N':
        print('Encerrando programa...')
        break

lista.sort(reverse=True)
print(f'Lista em ordem decrescente: {lista}')
print(f'Foram digitados {len(lista)} número(s).')

if 5 in lista:
    print(f'O valor 5 foi digitado {tot5} vez(es).')
    print('Posições onde aparece:')
    for i, v in enumerate(lista):
        if v == 5:
            print(f'→ Posição {i + 1}')

else:
    print('O valor 5 não foi digitado nenhuma vez.')