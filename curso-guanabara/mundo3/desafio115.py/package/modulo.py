def ver_pessoas(): 
    
    try:
        with open('pessoas.txt', 'r', encoding= 'UTF-8') as arquivo:
            dados = arquivo.readlines()
            if not dados:
                print('Nenhuma pessoa cadastrada.')
                return
            
            print('{:=^50}'.format('='))
            print('{:^50}'.format('PESSOAS CADASTRADAS'))
            print('{:=^50}'.format('='))
            for pessoa in dados:
                nome, idade = pessoa.strip().split(';')
                print(f'{nome:<35} {idade:<5}anos(s)')
    except FileNotFoundError:
          print('Arquivo ainda não existe. Cadastre alguém primeiro.')
        
def cadastrar_pessoas(nome = '', idade = 0):

    with open('pessoas.txt', 'a', encoding = 'UTF-8') as arquivo:
        arquivo.write(f'{nome};{idade}\n')
        print('Cadastro feito com sucesso!')

def leiaint(msg):

    while True:
        valor = input(msg)
        try:
            return int(valor)
        except ValueError:
            print('\033[31mErro! Digite um valor inteiro válido.\033[m')

        
