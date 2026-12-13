# Analisador de textos
nome = input('Digite o seu nome completo: ')

sem_espaco = nome.replace(' ', '')
partes = nome.split()
primeiro_nome = partes[0]

print('Nome em maiúsculas:', nome.upper())
print('Nome em minúsculas:', nome.lower())
print('Total de letras sem espaços:', len(sem_espaco))
print('Letras no primeiro nome:', len(primeiro_nome))
