print('------------------')
print('CALCULANDO AUMENTO')
print('------------------')

salario = float(input('Digite o valor do seu atual salário: '))
print('Salários de 1250.00 ou abaixo receberão um aumento de 15%, os demais receberão um aumento de 10%.')

if salario > 1250.00:
    supsal = salario * 0.10
    salario = supsal + salario
    # supsal = salario * 10 /100
    print('Na sua faixa salárial o aumento será de 10%')
    print(f'O valor do aumento será R${supsal:.2f}')
    print(f'Seu salário com o aumento ficará R${salario:.2f}.')

else:
    infsal = salario * 0.15
    salario = infsal + salario
    # infsal = salario * 15 /100
    print('Na sua faixa salárial o aumento será de 15%')
    print(f'O valor do aumento será R${infsal:.2f}')
    print(f'Seu salário com o aumento ficará R${salario:.2f}.')
    
# print('------------------')
# print('CALCULANDO AUMENTO')
# print('------------------')

# salario = float(input('Digite o valor do seu atual salário: '))
# print('Salários de R$1250,00 ou abaixo receberão um aumento de 15%, os demais receberão um aumento de 10%.')

# Calculando o aumento
# if salario > 1250.00:
    # aumento = salario * 0.10
    # print('Na sua faixa salarial o aumento será de 10%')
# else:
    # aumento = salario * 0.15
    # print('Na sua faixa salarial o aumento será de 15%')

# Novo salário
# novo_salario = salario + aumento

# Mostrando resultados formatados
# print(f'O valor do aumento será R${aumento:.2f}')
# print(f'Seu salário com o aumento ficará R${novo_salario:.2f}')
