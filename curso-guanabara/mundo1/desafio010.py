cart = float(input('Digite o valor que sua você tem na carteira: '))

us = 5.34
dolar = cart / us

print('Com R$ {:.2f}, você pode comprar US$ {:.2f} dolar'.format(cart, dolar))