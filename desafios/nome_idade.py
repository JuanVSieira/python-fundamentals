def leia_nome():
    while True:
        nome = input('Nome: ').strip()
        if nome.replace(' ', '').isalpha() and len(nome) >= 2:
            return nome
        else:
            print('Erro! Digite um nome válido.')


def leia_idade():
    while True:
        try:
            idade = int(input('Idade: '))
            return idade
        except ValueError:
            print('Erro! Digite uma idade válida.')


def cadastro(nome, idade):
    return f'Nome: {nome} | Idade: {idade}'


nome = leia_nome()
idade = leia_idade()

print(cadastro(nome, idade))

