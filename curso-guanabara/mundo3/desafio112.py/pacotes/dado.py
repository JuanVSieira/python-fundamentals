def leiadinheiro(msg):
    while True:
        n = input(msg).strip()
        
        n = n.replace(',', '.')

        try:
            valor = float(n)
            return valor
        except ValueError:
            print('\033[31mErro! Digite um valor numérico válido.\033[m')
