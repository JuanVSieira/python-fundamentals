nome = str(input('Digite seu nome: '))

print(nome.upper())                  # tudo em maiúsculas
print(nome.lower())                  # tudo em minúsculas
print(len(nome.replace(' ', '')))    # total de letras (sem contar espaços)

dividido = nome.split()              # divide o nome em palavras
print(dividido[0])                   # mostra o primeiro nome
print(len(dividido[0]))              # mostra o tamanho do primeiro nome
