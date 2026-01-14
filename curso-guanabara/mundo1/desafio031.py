print('----------------------------')
print('Calcule o valor da passagem!')
print('-----------VIAGEM-----------')

dist = int(input('Qual a distância em KM?'))

print('Distâncias abaixo de 200km serão cobradas o valor de R$0,50 por km')
print('Distâncias acima de 200km serão cobradas o valor de R$0,45 por km')
print(f'A distância a ser percorrida é {dist:.2f} KM')

if dist <= 0:
    print("Distância inválida! Digite um valor positivo.")
elif dist <= 200:
    abkm = dist * 0.50
    print(f'O valor de cada KM será de R$0,50, totalizando R${abkm:.2f}')
else:
    ackm = dist * 0.45
    print(f'O valor de cada KM será de R$0,45, totalizando R${ackm:.2f}')
