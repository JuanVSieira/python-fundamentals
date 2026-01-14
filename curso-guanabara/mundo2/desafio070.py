from time import sleep

azclaro = '\033[1;36m'
rosa = '\033[1;35m'
azul = '\033[1;34m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
vermelho = '\033[1;31m'
reset = '\033[m'

produto = 0
quant = 0
totpreço = 0
menorp = 0
menorn = ''

print(f'{azclaro}{"=" * 50}{reset}')
print('{:^50}'.format(f'{rosa}🛍️  CADASTRO DE PRODUTOS!  🛍️{reset}'))
print(f'{azclaro}{"=" * 50}{reset}')

while True: 
    nome = str(input(f'\n{amarelo}Nome do produto: {reset}')).strip().capitalize()
    preço = float(input(f'{amarelo}Valor do produto (R$): {reset}'))
    quant += 1
    totpreço += preço

    if quant == 1 or preço < menorp:
        menorp = preço
        menorn = nome

    if preço > 1000:
        produto += 1

    resp = str(input(f'{azul}Deseja continuar cadastrando? [S/N]: {reset}')).strip().upper()
    while resp not in ('S', 'N'):
        print(f'{vermelho}Resposta inválida! Tente novamente.{reset}')
        resp = str(input(f'{amarelo}Deseja continuar? [S/N]: {reset}')).strip().upper()
    
    if resp == 'N':
        print(f'\n{vermelho}{"=" * 50}{reset}')
        sleep(0.7)
        print(f'{vermelho}Encerrando programa...{reset}')
        sleep(0.7)
        print(f'{vermelho}{"=" * 50}{reset}')
        break

sleep(0.5)
print(f'\n{verde}Quantidade de produtos cadastrados:{reset} {amarelo}{quant}{reset}')
sleep(0.3)
print(f'{verde}Produtos acima de R$1000,00:{reset} {amarelo}{produto}{reset}')
sleep(0.3)
print(f'{verde}Produto mais barato:{reset} {amarelo}{menorn}{reset} {verde}custando apenas{reset} {amarelo}R${menorp:.2f}{reset}')
sleep(0.3)
print(f'{verde}Valor total dos produtos cadastrados:{reset} {amarelo}R${totpreço:.2f}{reset}')
sleep(0.3)
print(f'{azclaro}{"=" * 50}{reset}')
print(f'{rosa}Programa finalizado com sucesso!{reset}')
print(f'{azclaro}{"=" * 50}{reset}')
