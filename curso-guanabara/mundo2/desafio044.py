print('-' * 25)
print('CALCULADOR DE VALOR')
print('-' * 25)

produto = float(input('Qual o valor do produto? R$'))
forma = str(input('Digite a forma de pagamento (DINHEIRO, CHEQUE ou CARTÃO): ')).upper()

if forma == 'DINHEIRO' or forma == 'CHEQUE':
    desc = produto * 0.10
    produto -= desc
    print(f'O produto passa a custar R${produto:.2f}. O valor do desconto foi R${desc:.2f}.')

elif forma == 'CARTÃO' or forma == 'CARTAO':
    quant = int(input('Quantidade de parcela(s): '))
    if quant == 1:
        desc = produto * 0.05
        produto -= desc
        print(f'Pagamento em 1x: desconto de R${desc:.2f}. Total: R${produto:.2f}.')
    elif quant == 2:
        print(f'Pagamento em 2x: sem juros. Total: R${produto:.2f}.')
    else:
        juros = produto * 0.20
        produto += juros
        print(f'Pagamento em {quant}x: acréscimo de R${juros:.2f}. Total: R${produto:.2f}.')
else:
    print('Forma de pagamento inválida! Tente novamente.')




         