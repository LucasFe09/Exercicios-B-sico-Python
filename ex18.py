import math
angulo = float(input('Informe o valor do angulo: '))
angulo_radianos = math.radians(angulo)
seno = math.sin(angulo_radianos)
cos = math.cos(angulo_radianos)
tan = math.tan(angulo_radianos)
print('O valor de seno é: {:.2f}, cosseno é: {:.2f} e a tangente é: {:.2f}'.format(
    seno, cos, tan))
