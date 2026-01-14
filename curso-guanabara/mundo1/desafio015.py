print('Calcule o aluguel do carro!')
print('---------------------------')

km = float(input('Quantos KM o carro percorreu?'))
dia = int(input('Por quantos dias ele foi alugado?')) 

diaria = 60
km_r = 0.15

total = (diaria * dia) + (km * km_r)

print('O total a pagar é {:.2f}'.format(total))
