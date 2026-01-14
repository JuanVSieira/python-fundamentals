import intandfloat
 

n = intandfloat.leiaint('Número inteiro: ')
f = intandfloat.leiafloat('Número real:   ')

print(f'Valor inteiro: {n}')
print(f'Valor real: {f:.2f}'.replace('.', ','))