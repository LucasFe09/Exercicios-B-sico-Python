from math import hypot
co = float(input('Digite o comprimeinto do cateto Oposto: '))
ca = float(input('Digite o comprimeinto do cateto adjacente: '))
soma_hip = hypot(co, ca)
print('A hipotenusa vai medir {:.2f}'.format(soma_hip))


# cat_oposto = float(input('Digite o comprimeinto do cateto Oposto: '))
# cat_adjacente = float(input('Digite o comprimeinto do cateto adjacente: '))
# soma_quadrados = (cat_oposto ** 2) + (cat_adjacente ** 2)
# hipotenusa = soma_quadrados ** 0.5
# print('O comprimento da Hipotenusa é {}'.format(hipotenusa))
