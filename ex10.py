# CALCULANDO METROS QUADRADOS E QUANTIDADE DE TINTA POR METRO QUADRADO.
altura = float(input('Digite a altura da parede: '))
largura = float(input('Digite a largura da parede: '))
metros_quadrados = altura * largura
qtd_tinta = metros_quadrados / 2
print('A parede tem {} metros quadrados e é necessário {} litros de tinta para pintar.'.format(
    metros_quadrados, qtd_tinta))
