from time import sleep

print('{:=^50}'.format('='))
print('{:^50}'.format('SEM DUPLICATAS!'))
print('{:=^50}'.format('='))

lista = []

while True:
    num = int(input('\nDigite um valor: '))
    
    if num in lista:
        print('Valores duplicados não serão aceitos!')
    else:
        print('Adicionando número...')
        lista.append(num)
        sleep(0.3)
        print('Número adicionado com sucesso!')

    resp = input('\nVocê deseja continuar? [S/N]: ').strip().upper()
    while resp not in ('S', 'N'):
        print('Resposta inválida! Tente novamente.')
        resp = input('Você deseja continuar? [S/N]: ').strip().upper()

    if resp == 'N':
        print('Encerrando programa...')
        sleep(0.5)
        break

lista.sort()
print(f'Os valores digitados em ordem crescente foram {lista}.')
