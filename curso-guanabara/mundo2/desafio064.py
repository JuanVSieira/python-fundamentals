from time import sleep

print('\033[1;34m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;33mNÚMERO PROIBIDO!!!\033[m'))
print('\033[1;34m{:=^50}\033[m'.format('='))


num = 0
dig = 1
totnum = 0

while num != 999:
    num = int(input(f'Digite o {dig}° valor: '))
    if num != 999:
        totnum += num
        dig += 1
    elif num == 999:
        print('O número proibido foi digitado!')
        sleep(0.5)
        print('Encerrando programa...')
    else:
        print('Resposta invalída! Digite um número inteiro.')

dig = dig - 1 
media =  totnum / dig  

print(f'Foram digitados {dig} números validos.')
sleep(0.5)
print(f'A soma entre todos os valores resulta em {totnum}.')
sleep(0.5)
print(f'A média desses valores é {media:.2f}.')
