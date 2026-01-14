import math

ang = float(input('Digite o ângulo em graus: '))

rad = math.radians(ang)

cos = math.cos(rad)
seno = math.sin(rad)
tan = math.tan(rad)

print('O cosseno de {:.1f}° é {:.4f}'.format(ang, cos))
print('O seno de {:.1f}° é {:.4f}'.format(ang, seno))
print('A tangente de {:.1f}° é {:.4f}'.format(ang, tan))