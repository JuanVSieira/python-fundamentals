from time import sleep

cadastro = list()

while True:
    nome = str(input('NOME: ')).capitalize()

    sexo = ''
    while sexo not in ('F', 'M'):
        sexo = input('SEXO [F/M]: ').strip().upper()
        if sexo not in ('F', 'M'):
            print('Sexo inválido! Tente novamente.')

    idade = int(input(f'Digite sua idade {nome}: '))

    cadastro.append({
        'nome': nome,
        'sexo': sexo,
        'idade': idade
    })

    resp = ''
    while resp not in ('S', 'N'):
        resp = input('Continuar cadastrando? [S/N]: ').strip().upper()
        if resp not in ('S', 'N'):
            print('Resposta inválida! Tente novamente.')

    if resp == 'N':
        print('Encerrando programa...')
        sleep(0.7)
        break

print('-=' * 25)


print(f'Total de pessoas cadastradas: {len(cadastro)}')

totidade = 0
for pessoa in cadastro:
    totidade += pessoa['idade']

media = totidade / len(cadastro)
print(f'Média das idades: {media:.2f}')


print('Mulheres cadastradas:', end=' ')
for pessoa in cadastro:
    if pessoa['sexo'] == 'F':
        print(pessoa['nome'], end=' ')
print()


print('Pessoas acima da média:')
for pessoa in cadastro:
    if pessoa['idade'] > media:
        print(f'  {pessoa["nome"]} ({pessoa["idade"]} anos)')
