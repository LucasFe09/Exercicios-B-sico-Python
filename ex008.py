tabuada = int(input('Digite um número inteiro: '))
for multiplicador in range(1, 11):
    resultado = tabuada * multiplicador
    print('{} * {} = {}'.format(tabuada, multiplicador, resultado))
