import random

adv = random.randint(0, 5)

print('-' * 30)
print('ADIVINHE O NÚMERO ENTRE 0 A 5: ')
print('-' * 30)

n = int(input('Eu quero tentar o número: '))

if n == adv:
    print('Você acertou, parabéns!!!')
else:
    print(f'Não foi dessa vez :/ -> o número correto era {adv}')




