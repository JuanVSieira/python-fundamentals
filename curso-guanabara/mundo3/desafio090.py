aluno = dict()


aluno['nome'] = str(input('Nome do aluno: ')).capitalize()
aluno['media'] =  float(input(f'Média de {aluno["nome"]}: '))

if aluno['media'] >= 7:
    aluno ['sit'] = "aprovado"
else:
    aluno ['sit'] = "reprovado"

print(f'O aluno {aluno["nome"]} tem a média de {aluno["media"]:.2}.')
print(f'Média para ser aprovado é 7.0, com isso o {aluno["nome"]} está {aluno["sit"]}.')
