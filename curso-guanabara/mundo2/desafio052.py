print('{:=^40}'.format('='))
print('{:^40}'.format('\033[1;34mVERIFICADOR DE NÚMEROS PRIMOS\033[m'))
print('{:=^40}'.format('='))

num = int(input('\033[1;33mDigite um número inteiro:\033[m '))

total = 0

for c in range(1, num + 1):
    if num % c == 0:
        total += 1

if total == 2:
    print(f'\033[1;32m{num} É UM NÚMERO PRIMO!\033[m 🎯')
else:
    print(f'\033[1;31m{num} NÃO É PRIMO.\033[m ❌')


#import math

#print('{:=^40}'.format('='))
#print('{:^40}'.format('\033[1;34mVERIFICADOR DE NÚMEROS PRIMOS (OTIMIZADO)\033[m'))
#print('{:=^40}'.format('='))

#num = int(input('\033[1;33mDigite um número inteiro:\033[m '))

#if num < 2:
#    print(f'\033[1;31m{num} NÃO É PRIMO.\033[m ❌')
#else:
#    primo = True
#    for c in range(2, int(math.sqrt(num)) + 1):
#        if num % c == 0:
#            primo = False
#            break
#
#    if primo:
#        print(f'\033[1;32m{num} É UM NÚMERO PRIMO!\033[m 🎯')
#    else:
#        print(f'\033[1;31m{num} NÃO É PRIMO.\033[m ❌')
