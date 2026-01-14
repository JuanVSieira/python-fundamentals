import random

aluno1 = str(input('Digite o nome do 1° aluno: '))
aluno2 = str(input('Digite o nome do 2° aluno: '))
aluno3 = str(input('Digite o nome do 3° aluno: '))
aluno4 = str(input('Digite o nome do 4° aluno: '))

alunos = [aluno1, aluno2, aluno3, aluno4]
sorteio = random.choice(alunos)

print('O aluno escolhido para sortear o quadro foi  {}'.format(sorteio))