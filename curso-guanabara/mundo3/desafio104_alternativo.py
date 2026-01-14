def leiaint(msg):

    n = input(msg)

    while not n.lstrip('-').isdigit():  
        print('\033[31mErro! Digite um valor inteiro.\033[m')
        n = input(msg)

    return int(n)


n = leiaint("Digite um número: ")
print(f"Valor digitado: {n}.")
