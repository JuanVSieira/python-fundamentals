import random

limitkm = random.randint(1, 250)

if limitkm > 80:
    print(f'Você passou a {limitkm}km, acima do limite de 80km, está sendo multado por conta disso!')
    multa = limitkm - 80
    totmulta = 7 * multa
    print(f'Sua multa totalizou no valor de R${totmulta:.2f}! ')

else:
    print(f'Você passou a {limitkm}km, dentro do limite de velocidade!')