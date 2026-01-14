#num = str(input('Digite um numero entre 0 e 9999: '))
#num.split()
# print('Unidade', (num[3]))
# print('Dezena', (num[2]))
# print('Centena', (num[1]))
# print('Milhar', (num[0]))

num = int(input('Digite um número: '))

u = num // 1 % 10 
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10

print('Unidade {}'.format(u))
print('Dezena  {}'.format(d))
print('Centena {}'.format(c))
print('Milhar  {}'.format(m))