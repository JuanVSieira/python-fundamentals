salario = float(input('Digite o seu salário: '))

aumento = salario * 0.15      # aumento = salario + (salario * 15 / 100)
novo_salario = aumento + salario

print('O antigo salário era {:.2f}. O salário com o aumento mudou para {:.2f}'.format(salario, novo_salario))