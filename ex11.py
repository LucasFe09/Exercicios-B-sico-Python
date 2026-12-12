preco_prod = float(input('Digite o preço do produto: '))
desconto = preco_prod * 0.05
preco_desc = preco_prod - desconto
print('O valor do produto com desconto é {:.2f} reais.'.format(preco_desc))
