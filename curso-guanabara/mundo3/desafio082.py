from time import sleep

lista = []
par = []
impar = []

while True:
    num = int(input('Digite um valor inteiro: '))
    lista.append(num)

    resp = str(input('Deseja continuar? [S/N]: ')).strip().upper()
    while resp not in ('S', 'N'):
        print('Resposta invalída! Tente novamente.')
        resp = str(input('Deseja continuar? [S/N]')).strip().upper()
    
    if resp == 'N':
        print('Encerrando programa...')
        sleep(0.5)
        break

for valor in lista:
    if valor % 2 == 0:
        par.append(valor)
    else:
        impar.append(valor)


print(f'Lista completa: {lista}')
print(f'Lista par: {par}')
print(f'Lista impar: {impar}')
    

