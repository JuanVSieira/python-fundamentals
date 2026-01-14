import datetime 

print('-' * 20)
print('CATEGORIAS NATAÇÃO')
print('-' * 20)

ano_atual = datetime.date.today().year
ano = int(input('Digite o ano de seu nascimento: '))

idade = ano_atual - ano

if idade <= 9:
    print(f'Você tem {idade} ano(s), sua categoria é  Mirim.')
elif 10 <= idade <= 14:
    print(f'Você tem {idade} anos, sua categoria é  Infantil.')
elif 15 <= idade <= 19:
    print(f'Você tem {idade} anos, sua categoria é Junior.')
elif idade == 20:
    print(f'Você tem {idade} anos, sua categoria é Sênior.')
elif idade > 20:
    print(f'Você tem {idade} anos, sua categoria é Master.')


#import datetime

#print('-' * 20)
#print('CATEGORIAS NATAÇÃO')
#print('-' * 20)

#ano_atual = datetime.date.today().year
#ano = int(input('Digite o ano de seu nascimento: '))

#idade = ano_atual - ano

#if idade <= 9:
#    print(f'Você tem {idade} ano(s), sua categoria é Mirim.')
#elif idade <= 14:
#    print(f'Você tem {idade} anos, sua categoria é Infantil.')
#elif idade <= 19:
#    print(f'Você tem {idade} anos, sua categoria é Júnior.')
#elif idade == 20:
#   print(f'Você tem {idade} anos, sua categoria é Sênior.')
#else:
#    print(f'Você tem {idade} anos, sua categoria é Master.')
