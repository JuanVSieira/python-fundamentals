from time import sleep

azul = '\033[1;34m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
vermelho = '\033[1;31m'
reset = '\033[m'

print(f'{azul}{"=" * 50}{reset}')
print(f'{amarelo}{"💵 CAIXA ELETRÔNICO 💵":^50}{reset}')
print(f'{azul}{"=" * 50}{reset}')

while True:
    try:
        saque = int(input(f'\n{verde}Digite o valor do saque (0 para sair): R$ {reset}'))

        if saque == 0:
            print(f'\n{vermelho}Encerrando o programa...{reset}')
            sleep(0.7)
            print(f'{azul}{"=" * 50}{reset}')
            break

        if saque < 0:
            print(f'{vermelho}Valor inválido! Digite um número positivo.{reset}')
            continue

        total = saque
        ced = 50
        total_ced = 0

        print(f'\n{amarelo}Contando as notas...{reset}')
        sleep(0.5)

        while True:
            if total >= ced:
                total -= ced
                total_ced += 1
            else:
                if total_ced > 0:
                    print(f'{verde}{total_ced} nota(s) de R$ {ced}{reset}')
                if ced == 50:
                    ced = 20
                elif ced == 20:
                    ced = 10
                elif ced == 10:
                    ced = 1
                total_ced = 0
                if total == 0:
                    break

        print(f'{azul}{"-" * 50}{reset}')
        sleep(0.5)
        print(f'{verde}Saque realizado com sucesso!{reset}')
        print(f'{azul}{"-" * 50}{reset}')

    except ValueError:
        print(f'{vermelho}Erro: digite apenas números inteiros!{reset}')
