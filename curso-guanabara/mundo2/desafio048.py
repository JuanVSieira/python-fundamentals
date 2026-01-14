print('{:=^40}'.format('='))
print('{:^60}'.format('\033[4;35mSOMENTE MÚLTIPLOS ÍMPARES DE 3!!!\033[m'))
print('{:=^40}'.format('='))

s = 0
count = 0

print('\033[1;34mMúltiplos ímpares entre 1 e 500:\033[m')

for c in range(1, 501, 2):  # só ímpares
    if c % 3 == 0:
        s += c
        count += 1

print('\n' + '=' * 40)
print(f'\033[1;36mQuantidade de múltiplos ímpares de 3:\033[m {count}')
print(f'\033[1;32mSoma total dos múltiplos ímpares de 3:\033[m \033[1;31m{s}\033[m')
print('=' * 40)

