print('\033[1;35m{:=^50}\033[m'.format('='))
print('{:^50}'.format('\033[1;36m🧍 VALIDAÇÃO DE SEXO 🧍\033[m'))
print('\033[1;35m{:=^50}\033[m'.format('='))

sexo = ''

while sexo not in ('M', 'F'):
    sexo = input('\033[1;33mDigite seu sexo [M/F]: \033[m').strip().upper()
    if sexo not in ('M', 'F'):
        print('\033[1;31m❌ Sexo inválido! Digite novamente.\033[m')
    else:
        print('\033[1;32m✅ Sexo válido!\033[m')

print('\033[1;35m-\033[m' * 50)
if sexo == 'M':
    print(f'\033[1;34mSeu sexo é MASCULINO! 👨\033[m')
else:
    print(f'\033[1;35mSeu sexo é FEMININO! 👩\033[m')
print('\033[1;35m-\033[m' * 50)
