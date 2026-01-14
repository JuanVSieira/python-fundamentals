def metade(met, sit = False):
    m = met / 2
    return real(m) if sit else m
        
def dobro(dob, sit = False):
    d = dob * 2
    return real(d) if sit else d

def aumentar(aum, taxa, sit = False):
    a =  aum + (aum * taxa / 100)
    return real(a) if sit else a

def diminuir(dim, taxa, sit = False):
    resp =  dim - (dim * taxa / 100)
    return real(resp) if sit else resp

def real(real):
    return f'R$%{real:.2f}'.replace('.', ',')