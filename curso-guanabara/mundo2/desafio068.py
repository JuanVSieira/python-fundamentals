from random import randint
from time import sleep

print('\033[1;35m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[4;33mJOGO DO PAR OU ÍMPAR\033[m'))
print('\033[1;35m{:=^50}\033[m'.format('='))

totplayer = 0

while True:
    pc = randint(0, 10)
    player = int(input('\nDigite seu número (0–10): '))
    jogada = str(input('Par ou Ímpar? [P/I] ')).strip().upper()

    soma = player + pc
    resultado = 'P' if soma % 2 == 0 else 'I'

    print(f'\nVocê jogou {player} e o PC jogou {pc}. Total de {soma}.')
    sleep(0.5)

    if jogada == resultado:
        totplayer += 1
        print('\033[1;32mVocê venceu!\033[m 😎')
        print(f'\033[1;33mVitórias consecutivas:\033[m {totplayer}')
    else:
        print('\033[1;31mVocê perdeu!\033[m 😢')
        print(f'\033[1;33mTotal de vitórias:\033[m {totplayer}')
        break

    if totplayer == 3:
        print('🔥 Você ganhou 3 vezes seguidas! Continua incrível!')
    elif totplayer == 5:
        print('💥 5 vitórias seguidas! A máquina está em choque!')
    elif totplayer == 7:
        print('👑 7 vitórias seguidas! Você é uma lenda!')