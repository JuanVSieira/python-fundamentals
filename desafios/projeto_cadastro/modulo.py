from time import sleep
from database import inserir_pessoa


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

def cadastrar_pessoa(nome, idade):

    inserir_pessoa(nome, idade)
    print('Cadastro feito com sucesso!')

def listar_pessoas():
    try:
        with open('lista.txt', 'r', encoding= 'UTF-8') as arquivo:
            dados = arquivo.readlines()
            if not dados:
                print('Nenhuma pessoa cadastrada.')
                return
            
            titulo('=', 50, 'PESSOAS CADASTRADAS')
            for pessoa in dados:
                nome, idade = pessoa.strip().split(';')
                print(f'{nome:<35}{idade:<5}ano(s)')
    except FileNotFoundError:
        print('Arquivo inexistente. Faça o cadastro de pessoas primeiro.')

def menu():

    while True:
        print('''
        1 - Cadastrar pessoas
        2 - Listar pessoas
        3 - Sair
                ''')
        
        resp = input('Digite sua opção: ').strip()

        if resp == '1':
            nome = leia_nome()
            idade = leia_idade()
            cadastrar_pessoa(nome, idade)
        elif resp == '2':
            listar_pessoas(                                                         )
        elif resp == '3':
            print('\nEncerrando programa...')
            sleep(1)
            titulo('-', 50, 'OBRIGADO POR UTILIZAR!')
            break
        else:
            print('Digite uma opção válida!')

def titulo(caractere = '=', tamanho = 30, title = ''):
    print(caractere * tamanho)
    print(title.center(tamanho))
    print(caractere * tamanho)

if __name__ == "__main__":
    pass
