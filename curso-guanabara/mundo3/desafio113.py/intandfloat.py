def leiaint(num):

    while True:
        valor = input(num)
        try:
            return int(valor)
        except ValueError:
            print('\033[31mErro! Digite um valor inteiro válido.\033[m')
     
def leiafloat(num): 

    while True:
        valor = input(num).replace(',', '.')
        try:
            return float(valor)
        except  ValueError:
            print('\033[31mErro! Digite um valor real válido.\033[m')