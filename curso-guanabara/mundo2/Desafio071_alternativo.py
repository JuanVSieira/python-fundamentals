print('=' * 40)
print('{:^40}'.format('💵 CAIXA ELETRÔNICO 💵'))
print('=' * 40)

saque = int(input('Valor do saque: R$ '))

cedulas = [50, 20, 10, 1]

print('\nNotas entregues:')

for ced in cedulas:
    qtde = saque // ced     
    saque %= ced            
    if qtde > 0:
        print(f'{qtde} nota(s) de R$ {ced}')

print('=' * 40)
print('Volte sempre ao Banco Python!')
print('=' * 40)
