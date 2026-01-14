from time import sleep

print('{:=^50}'.format('='))
print('{:^50}'.format('CADASTRO DE ALUNOS'))
print('{:=^50}'.format('='))

geral = []

while True:
    nota = []
    nome_media = []

    nome = str(input('\nNome do aluno: '))
    nota.append(float(input('1° Nota: ')))
    nota.append(float(input('2° Nota: ')))

    nome_media.append(nome)
    nome_media.append(nota[:])
    nome_media.append((nota[0] + nota[1]) / 2)
    
    geral.append(nome_media[:])
    
    resp = ''
    while resp not in ('S', 'N'):
        resp = str(input('Deseja continuar? [S/N]: ')).strip().upper()
        if resp not in ('S', 'N'):
            print('Resposta inválida! Tente novamente.')
    
    if resp == 'N':
        print('Encerrando programa...')
        sleep(0.7)
        break

print('=' * 50)
print('{:^50}'.format('TABELA DOS ALUNOS!'))
print('=' * 50)

print(f'{"No.":<4}{"NOME":<15}{"MÉDIA":>10}') 
print('-' * 29) 
for c, v in enumerate(geral):
    print(f'{c:<4}{geral[c][0]:<15}{geral[c][2]:>10}')

print('-' * 29)

while True:
    aluno = int(input('Mostrar notas de qual aluno? (999 interrompe): '))

    if aluno == 999:
        print('Encerrando...')
        sleep(0.3)
        break
    
    if aluno < 0 or aluno >= len(geral):
         print(f'Aluno inexistente!')
    else:
         print(f'As notas do {geral[aluno][0]} são: {geral[aluno][1]}')

print('\nAgradecemos a utilização do nosso programa! :)')