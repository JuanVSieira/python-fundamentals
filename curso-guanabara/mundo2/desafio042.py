print('-' * 25)
print('VERIFICADOR DE TRIÂNGULO')
print('-' * 25)

a = int(input('Digite a 1ª reta: '))
b = int(input('Digite a 2ª reta: '))
c = int(input('Digite a 3ª reta: '))

# Verificação se as retas podem formar um triângulo
if a + b <= c or b + c <= a or a + c <= b:
    print('Não é possível formar um triângulo!')
else:
    if a == b == c:
        print('Este triângulo tem todos os lados iguais! Logo, é um triângulo Equilátero.')
    elif a == b or b == c or a == c:
        print('Este triângulo tem dois lados iguais! Logo, é um triângulo Isósceles.')
    else:
        print('Este triângulo tem todos os lados diferentes! Logo, é um triângulo Escaleno.')


#print('-' * 25)
#print('VERIFICADOR DE TRIÂNGULO')
#print('-' * 25)

#a = int(input('Digite a 1° reta: '))
#b = int(input('Digite a 2° reta: '))
#c = int(input('Digite a 3° reta: '))

#if a + b < c or b + c < a  or a + c < b:
#    print ('Não é possìvel formar um triângulo!')
#else:
#   if a == b and a == c and b == c:
#    print('Este triângulo tem todos os lados iguais! Logo podemos chama-ló de um triângulo Equilátero.')
#   elif a == b or b == c or a == c:
#    print('Este triângulo tem 2 lados iguais! Logo podemos chama-ló de um triângulo Isósceles.')
#   elif a != b and a != c and b != c:
#    print('Este triângulos tem todos os lados diferentes! Logo podemos chama-lo de um triângulo Escaleno.')