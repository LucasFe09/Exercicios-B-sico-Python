dias_alugado = int(input('Informe a quantidade de dias que usu o carro: '))
km_percorridos = float(input('Informe a quantos Km rodados: '))
valor_total = (dias_alugado * 60) + (km_percorridos * 0.15)
print('O valor total é R${} reais!'.format(valor_total))
