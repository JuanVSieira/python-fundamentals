from time import sleep

azul = '\033[1;34m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
vermelho = '\033[1;31m'
reset = '\033[m'

totage = 0
totman = 0
totwoman = 0
totpessoas = 0

print(f'{azul}{("=" * 50)}{reset}')
print(f'{amarelo}{"📋 CADASTRO DE PESSOAS":^50}{reset}')
print(f'{azul}{("=" * 50)}{reset}')

while True:
    idade = int(input(f'\n{verde}Digite sua idade: {reset}'))
    sexo = str(input(f'{verde}Digite seu sexo [M/F]: {reset}')).strip().upper()

    while sexo not in ('M', 'F'):
        print(f'{vermelho}Sexo inválido! Digite apenas M ou F.{reset}')
        sexo = str(input(f'{verde}Digite seu sexo [M/F]: {reset}')).strip().upper()

    totpessoas += 1

    if idade >= 18:
        totage += 1
    if sexo == 'M':
        totman += 1
    if sexo == 'F' and idade < 20:
        totwoman += 1

    resp = str(input(f'{amarelo}Continuar cadastrando? [S/N]: {reset}')).strip().upper()
    while resp not in ('S', 'N'):
        print(f'{vermelho}Resposta inválida! Digite apenas S ou N.{reset}')
        resp = str(input(f'{amarelo}Continuar cadastrando? [S/N]: {reset}')).strip().upper()

    if resp == 'N':
        print(f'\n{azul}{"=" * 50}{reset}')
        sleep(0.5)
        print(f'{vermelho}Encerrando programa...{reset}')
        sleep(0.5)
        print(f'{azul}{"=" * 50}{reset}')
        break

print(f'\n{amarelo}{"📊 RESULTADOS FINAIS":^50}{reset}')
print(f'{azul}Total de pessoas cadastradas:{reset} {totpessoas}')
print(f'{azul}Pessoas com mais de 18 anos:{reset} {totage}')
print(f'{azul}Homens cadastrados:{reset} {totman}')
print(f'{azul}Mulheres com menos de 20 anos:{reset} {totwoman}')
