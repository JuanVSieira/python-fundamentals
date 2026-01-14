n1 = int (input ('Digite o 1° valor: '))
n2 = int (input ('Digite o 2° valor: '))
s = n1 + n2
sub = n1 - n2
multi = n1 * n2
div = n1 / n2
divint = n1 // n2
expo = n1 ** n2
restodiv = n1 % n2

print ('----------')
print ('Resultados')
print ('----------')
print ('Soma {} \n Subtração {} \n Multiplicação {} \n Divisão {} \n Divisão inteira {} \n Expoente {} \n Resto da divisão {}'.format(s, sub, multi, div, divint, expo, restodiv) )