print('-------------------------')
print('VERIFICAR TRIÂNGULO')
print('-------------------------')

a = float(input('Digite o comprimento da 1ª reta: '))
b = float(input('Digite o comprimento da 2ª reta: '))
c = float(input('Digite o comprimento da 3ª reta: '))

# Verificando se é possível formar um triângulo
if a + b > c and a + c > b and b + c > a:
    print('É possível formar um triângulo!')
else:
    print('Não é possível formar um triângulo.')
