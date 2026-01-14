print('{:*^30}'.format('*'))
print('{:^30}'.format('\033[1;34mTABUADA PERSONALIZADA\033[m'))
print('{:*^30}'.format('*'))

num = int(input('\033[1;33mDigite um número: \033[m'))
print('-' * 30)
for c in range(1, 11):
    print(f'\033[1;36m{num} x {c:2} = {num * c:3}\033[m')
print('-' * 30)
