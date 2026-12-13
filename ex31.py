viagem = int(input('Digite a distância da sua viagem: '))
print('Você esta prestes a iniciar uma viagem de {}Km, Boa Viagem!'.format(viagem))
if viagem <= 200:
    custo = viagem * 0.50
    print('O valor da sua viagem é de {}R$'.format(custo))
else:
    custo = viagem * 0.45
    print('O valor da sua viagem é {}R$'.format(custo))
