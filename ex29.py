radar = int(input('Digite a velocidade do carro: '))
if radar > 80:
    excesso = radar - 80
    multa = excesso * 7
    print(
        'Você foi multado em {:.2f}R$ por excede o limite de velocidade de 80Km/h em {}Km/h.'.format(multa, excesso))
else:
    print('Você esta dentro do limite de velocidade {}!'.format(radar))
