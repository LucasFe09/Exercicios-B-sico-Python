import random
n = int(input('Tente adivinhar o número entre 0 e 5: '))
numero_secreto = random.randint(0, 5)
if n == numero_secreto:
    print('Você acertou!')
else:
    print('você errou!')
