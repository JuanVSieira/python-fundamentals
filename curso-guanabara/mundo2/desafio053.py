print('{:=^20}'.format('='))
print('{:^20}'.format('\033[4;31mÉ PÁLINDROMO?\033[m'))
print('{:=^20}'.format('='))


frase = str(input('Digite uma frase: ')).upper().replace(' ', '')

# Inverter a string
inversa = frase[::-1]

print(f'Frase normal: {frase}')
print(f'Frase invertida: {inversa}')

if frase == inversa:
    print('\033[1;32mEssa frase é um PALÍNDROMO!\033[m')
else:
    print('\033[1;33mEssa frase\033[m \033[31mNÃO\033[m \033[1;33mé um palíndromo!\033[m')
