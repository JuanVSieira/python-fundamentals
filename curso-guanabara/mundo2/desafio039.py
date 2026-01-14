import datetime

print('-' * 20)
print('ALISTAMENTO MILITAR')
print('-' * 20)

nasc = int(input('Digite o ano do seu nascimento: '))

ano = datetime.date.today().year
idade = ano - nasc
prazo = 18

if idade  == 18:
    print('Você está na hora de se alistar!')
elif idade < 18:
    prazo = prazo - idade
    print('Você ainda vai se alistar! Faltam {} ano(s) para o alistamento.'.format(prazo))
else:
    prazo = idade - prazo
    print('Já passou {} ano(s) do seu alistamento. Tome cuidado!'.format(prazo))

    #import datetime

#print('-' * 20)
#print('ALISTAMENTO MILITAR')
#print('-' * 20)

#nasc = int(input('Digite o ano do seu nascimento: '))

# Captura o ano atual automaticamente
#ano_atual = datetime.date.today().year

# Calcula a idade
#idade = ano_atual - nasc
#
#if idade == 18:
#    print('Você está na hora de se alistar!')
#elif idade < 18:
#    faltam = 18 - idade
#    ano_alistamento = ano_atual + faltam
#    print(f'Você ainda vai se alistar! Faltam {faltam} ano(s).')
#    print(f'Seu alistamento será em {ano_alistamento}.')
#else:
#    atraso = idade - 18
#    ano_alistamento = ano_atual - atraso
#    print(f'Já se passaram {atraso} ano(s) do seu alistamento.')
#    print(f'Seu alistamento foi em {ano_alistamento}.')
