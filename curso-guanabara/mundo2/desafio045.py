import random

while True:
    print('\033[1;36m' + '-' * 30)
    print('        🎮 JOKENPÔ GAME 🎮')
    print('-' * 30 + '\033[m')

    # Escolha aleatória da máquina
    desktop = random.randint(1, 3)
    if desktop == 1:
        pc = 'PAPEL'
    elif desktop == 2:
        pc = 'PEDRA'
    else:
        pc = 'TESOURA'

    # Entrada do jogador
    player = str(input('\nFaça sua escolha (PEDRA, PAPEL ou TESOURA): ')).upper()

    print(f'\nA máquina escolheu \033[1;35m{pc}\033[m.')

    # Verificação do resultado
    if player == pc:
        print('\033[1;33mEMPATE!\033[m Os dois escolheram o mesmo.')
    elif (player == 'PEDRA' and pc == 'TESOURA') or \
         (player == 'TESOURA' and pc == 'PAPEL') or \
         (player == 'PAPEL' and pc == 'PEDRA'):
        print('\033[1;32m🎉 Você ganhou! Parabéns!\033[m')
    elif player in ['PEDRA', 'PAPEL', 'TESOURA']:
        print('\033[1;31m😢 Você perdeu!\033[m')
    else:
        print('\033[1;31mOpção inválida! Tente novamente.\033[m')

    # Pergunta se quer jogar novamente
    again = input('\nQuer jogar novamente? (S/N): ').strip().upper()
    if again != 'S':
        print('\033[1;34mObrigado por jogar! Até a próxima! 👋\033[m')
        break


#import random

#print('-' * 18)
#print('GO TO PLAY JOKENPÔ') 
#print('-' * 18)

#desktop = random.randint(1, 3)

#if desktop == 1:
#    pc = 'PAPEL'
#elif desktop == 2:
#    pc = 'PEDRA'
#elif desktop == 3:
#    pc = 'TESOURA'

#print('TENTE GANHAR DA MÁQUINA NO JOKENPÔ')
#player = str(input('Faça sua escolha (PEDRA, PAPEL OU TESOURA): ')).upper()

#if player == pc:
#    print(f'EMPATE! Os 2 escolheram {player}')
#else:
#    if player == 'PAPEL' and pc == 'TESOURA':
#        print(f'A máquina escolheu {pc}. Você perdeu!')
#    elif player == 'PAPEL' and pc == 'PEDRA':#
#        print(f'A máquina escolheu {pc}. Você ganhou. Parabéns!')
#    elif player == 'TESOURA' and pc == 'PEDRA':#
#        print(f'A máquina escolheu {pc}. Você perdeu!')
#    elif player == 'TESOURA' and pc == 'PAPEL':#
#        print(f'A máquina escolheu {pc}. Você ganhou. Parabéns!')
#    elif player == 'PEDRA' and pc == 'PAPEL':#
#        print(f'A máquina escolheu {pc}. Você perdeu!')
#    else:#
#        print(f'A máquina escolheu {pc}. Você ganhou. Parabéns!')
