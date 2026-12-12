import random
n1 = str(input('Primeiro Aluno: '))
n2 = str(input('Segundo Aluno: '))
n3 = str(input('Terceiro Aluno: '))
n4 = str(input('Quarto Aluno: '))
lista = [n1, n2, n3, n4]
sorteado = random.choice(lista)
print('O aluno sorteado foi: {}'.format(sorteado))


# import random
# alunos = ['Maria', 'Lucas', 'Julia', 'Alline', 'João']
# sortear = random.choice(alunos)
# print('O aluno sorteado foi:{}!'.format(sortear))
