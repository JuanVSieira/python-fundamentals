print('-' * 40)
print('PROGRAMA PARA APROVAÇÃO DE EMPRÉSTIMO')
print('-' * 40)

casa = float(input('Digite o valor da casa: R$'))
salario = float(input('Qual o seu salário: R$'))
ano = int(input('Em quanto tempo será pago (anos): '))

# cálculo da prestação mensal
meses = ano * 12
prest = casa / meses

# condição de aprovação (prestação até 30% do salário)
if prest > 0.30 * salario:
    print('Empréstimo negado!')
else:
    print('Empréstimo aprovado! Seja feliz na casa nova!')

print(f'\nValor da casa: R$ {casa:.2f}')
print(f'Salário: R$ {salario:.2f}')
print(f'Anos para pagar: {ano}')
print(f'Prestação mensal: R$ {prest:.2f}')
