print('{:=^40}'.format('='))
print('{:^40}'.format('\033[1;34mSOMA DOS NÚMEROS PARES\033[m'))
print('{:=^40}'.format('='))

totpar = 0

for c in range(1, 7):
    num = int(input(f'\033[1;33mDigite o {c}° valor:\033[m '))
    if num % 2 == 0:
        totpar += num

print(f'\033[1;32mA soma dos números inteiros pares digitados é {totpar}.\033[m')
