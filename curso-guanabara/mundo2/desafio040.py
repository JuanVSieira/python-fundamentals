print('-' * 20)
print('CALCULADOR DE NOTAS')
print('-' * 20)

n1 = int(input('Digite a primeira nota: '))
n2 = int(input('Digite a segunda nota: '))

media = (n1 + n2) / 2

if media < 5.0:
    print(f'Sua média foi de {media}, por conta disso você está reprovado!')
elif 5.0 <= media <= 6.9:
    print(f'Sua média foi de {media}, você está de recuperação!')
elif media >= 7.0:
    print(f'Sua média é {media}, parabéns! Você está aprovado.')

    