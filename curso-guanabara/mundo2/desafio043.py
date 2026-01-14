print('-' * 25)
print('ÍNDICE DE MASSA CORPÓREA')
print('-' * 25)

peso = float(input('Digite seu peso: '))
alt = float(input('Digite sua altura: '))

imc = peso / (alt ** 2)

if imc < 18.5:
    print(f'Seu IMC é {imc:.2f}, você está abaixo do peso ideal.')
elif 18.5 <= imc <= 25:
    print(f'Seu IMC é {imc:.2f}, você está no peso ideal. \033[1;32mParabéns!\033[m')
elif 25 < imc < 30:
    print(f'Seu IMC é {imc:.2f}, você está com sobrepeso.')
elif 30 <= imc < 40:
    print(f'Seu IMC é {imc:.2f}, você está com \033[1;33mObesidade.\033[m')
else:
    print(f'Seu IMC é {imc:.2f}, você está com \033[1;31;41mObesidade Mórbida\033[m. Procure ajuda!')

#print('-' * 30)
#print('ÍNDICE DE MASSA CORPÓREA (IMC)')
#print('-' * 30)

#peso = float(input('Digite seu peso (kg): '))
#altura = float(input('Digite sua altura (m): '))

#imc = peso / (altura ** 2)

#print(f'Seu IMC é {imc:.2f}')

#if imc < 18.5:
#    print('Classificação: Abaixo do peso.')
#elif imc < 25:
#    print('Classificação: Peso ideal. Parabéns!')
#elif imc < 30:
#    print('Classificação: Sobrepeso.')
#elif imc < 35:
#    print('Classificação: Obesidade grau I.')
#elif imc < 40:#
#    print('Classificação: Obesidade grau II.')
#else:#
#    print('Classificação: Obesidade grau III (mórbida). Procure acompanhamento médico.')
