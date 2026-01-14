larg = float(input('Digite a largura da parede (em metros): '))
alt = float(input('Qual a altura da parede (em metros): '))

area = larg * alt
tinta = area / 2


print('A área da parede é {:.2f}, para pintamos ela será necessario {:.2f} litros de tinta'.format(area, tinta))
