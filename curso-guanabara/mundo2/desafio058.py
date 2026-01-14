from random import randint

print('\033[1;35m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[1;33m🎯 ADIVINHE O NÚMERO!!! 🎯\033[m'))
print('\033[1;35m{:=^50}\033[m'.format('='))

pc = randint(0, 10)
tent = 0
keep = 'S'
resp = -1

while resp != pc and keep != 'N':
    resp = int(input('\033[1;36mTente adivinhar [Entre 0 e 10]: \033[m'))
    tent += 1
    if resp == pc:
        print('\033[1;32m🎉 Você conseguiu, PARABÉNS!!! 🎉\033[m')
    else:
        print('\033[1;31m❌ Resposta incorreta!\033[m')
        keep = str(input('Quer tentar novamente? [S/N] ')).strip().upper()

print('\033[1;35m{:=^50}\033[m'.format('='))

if resp == pc:
    print(f'\033[1;32m🏆 Você venceu em {tent} tentativa(s)!\033[m')
else:
    print(f'\033[1;31m💀 Você desistiu após {tent} tentativa(s). O número era {pc}.\033[m')
