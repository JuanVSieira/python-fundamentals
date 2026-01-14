from datetime import date

#Com dicionário

dados = {}

dados['nome'] = input('Nome: ').capitalize()
ano_nascimento = int(input('Ano de nascimento: '))

ano_atual = date.today().year
dados['idade'] = ano_atual - ano_nascimento

resp = input('Tem CTPS? [S/N]: ').strip().upper()

if resp == 'N':
    dados['ctps'] = 0
else:
    while True:
        ctps = input('Número da CTPS (7 dígitos): ')
        if len(ctps) == 7 and ctps.isdigit():
            dados['ctps'] = ctps
            break
        print('CTPS inválida!')

    while True:
        ano_contratacao = int(input('Ano de contratação: '))
        if ano_contratacao >= ano_nascimento + 14:
            break
        print('Ano inválido!')

    dados['ano_contratacao'] = ano_contratacao
    dados['salario'] = float(input('Salário: '))

    anos_trabalhados = ano_atual - ano_contratacao
    falta = 35 - anos_trabalhados
    dados['idade_aposentadoria'] = dados['idade'] + falta

print('\n--- RESULTADO ---')
for chave, valor in dados.items():
    print(f'{chave}: {valor}')
