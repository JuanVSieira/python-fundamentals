from time import sleep

pessoas = []

while True:
    lista = []
    lista.append(str(input('Nome: ')))
    lista.append(int(input('Peso: ')))

    pessoas.append(lista[:])

    resp = str(input('Cadastrar mais pessoas? [S/N]: ')).strip().upper()
    while resp not in ('S', 'N'):
        print('Resposta invalída! Tente novamente.')
        resp = str(input('Cadastrar mais pessoas? [S/N]: ')).strip().upper()
    
    if resp == 'N':
        print('Encerrando programa...')
        sleep(0.5)
        break

print(f'Quantidade de pessoa(s) cadastrada(s) {len(pessoas)}.')


maior = menor = pessoas[0][1]
for p in pessoas:
    if p[1] > maior:
        maior = p[1]
    if p[1] < menor:
        menor = p[1]

peso_maior = []
peso_menor = []

for p in pessoas:
    if p[1] == maior:
        peso_maior.append(p[0])
    if p[1] == menor:
        peso_menor.append(p[0])

print(f'\nPessoa(s) mais pesada(s) ({maior}kg): {peso_maior}')
print(f'Pessoa(s) mais leve(s) ({menor}kg): {peso_menor}')
    
