import random

al1 = str(input('Digite o nome do 1° aluno: '))
al2 = str(input('Digite o nome do 2° aluno: '))
al3 = str(input('Digite o nome do 3° aluno: '))
al4 = str(input('Digite o nome do 4° aluno: '))

alunos = [al1, al2, al3, al4]

random.shuffle(alunos)

print('A ordem de apresentação será:')
print('1° - {}'.format(alunos[0]))
print('2° - {}'.format(alunos[1]))
print('3° - {}'.format(alunos[2]))
print('4° - {}'.format(alunos[3]))
