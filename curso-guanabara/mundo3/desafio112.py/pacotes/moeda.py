def metade(met, sit = False):
    m = met / 2
    return real(m) if sit else m
        
def dobro(dob, sit = False):
    d = dob * 2
    return real(d) if sit else d

def aumentar(aum, taxa = 0, sit = False):
    a =  aum + (aum * taxa / 100)
    return real(a) if sit else a

def diminuir(dim, taxa = 0, sit = False):
    resp =  dim - (dim * taxa / 100)
    return real(resp) if sit else resp

def real(real):
    return f'R${real:.2f}'.replace('.', ',')

def resumo(num, aum = 0, reducao = 0):
    print('=' * 30)
    print('{:^30}'. format('RESUMO DO VALOR'))
    print('=' * 30)
    
    print(f'{"Preço informado:":<20}{real(num):>10}')
    print(f'{"Dobro do preço:":<20}{real(dobro(num)):>10}')
    print(f'{"Metade do preço:":<20}{real(metade(num)):>10}')
    print(f'{"80% de aumento:":<20}{real(aumentar(num, aum)):>10}')
    print(f'{"35% de redução:":<20}{real(diminuir(num, reducao)):>10}')

    print('=' * 30)
