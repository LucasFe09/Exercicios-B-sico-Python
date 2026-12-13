numero = int(input('Digite um número entre 0 a 9999: '))
unidade = numero % 10
dezena = (numero // 10) % 10
centena = (numero // 100) % 10
milhar = numero // 1000
print('A unidade é: {}, a dezena é: {},\n A centena é: {}, O milhar é: {} '.format(
    unidade, dezena, centena, milhar))
