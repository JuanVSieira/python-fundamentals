from datetime import date

#Sem dicionário

print('{:=^50}'.format('='))
print('{:^50}'.format('APOSENTADORIA'))
print('{:=^50}'.format('='))

nome = str(input('\nDigite seu nome: ')).capitalize()
ano_nascimento = int(input('Ano de nascimento: '))

ano_atual = date.today().year
idade = ano_atual - ano_nascimento 

resp = str(input('Você tem carteira de trabalho? [S/N]: ')).strip().upper()
if resp == 'N':
    ctps = 0
    print(f'Nome: {nome}')
    print(f'Idade: {idade}')
    print(f'CTPS: {ctps}')
    exit()

while True:
    ctps = str(input('Número da CTPS (7 dígitos): '))
    if len(ctps) == 7 and ctps.isdigit():
        print('CTPS valída!')
        break
    else:
        print('CTPS inválida! Tente novamente.')

while True:
    ano_contratacao = int(input('Ano de contratação: '))

    if ano_contratacao < ano_nascimento + 14:
        print('Ano de contratação inválido!')
    else:
        break


salario = float(input('Salário: '))

anos_trabalhados = ano_atual - ano_contratacao
falta = 35 - anos_trabalhados
idade_aposentadoria = idade + falta

if resp == 'S':
    print(f'Nome: {nome}')
    print(f'Idade: {idade}')
    print(f'CTPS: {ctps}')
    print(f'Ano de contratação: {ano_contratacao}')
    print(f'Salário: {salario:.2f}')
    print(f'Você completará 35 anos de contribuinte no ano de {ano_contratacao + 35}. Quando estiver com {idade_aposentadoria} ano(s)')

