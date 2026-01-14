def notas(*num, sit=False):
    """
    Verifica o boletim de um aluno e retorna um boletim.

    Parâmetro:
            num (float): Uma ou mais notas de aluno.
            sit (bool): (opcional) Por padrão recebe =False
                       Escolher se quer ou não mostar a situação do aluno.
                       Baseia-se na média: (Boa, Razoável ou Ruim).;
    
    Return:
        Retorna um dict com:
            Quantidade de notas declaradas;
            Maior nota;
            Menor nota;
            Media;
            Situação (opcional)
    """

    boletim = dict()

    boletim ['Notas declaradas:'] = len(num)

    totnota = 0 
    menor_nota = num[0]
    maior_nota = num[0]

    for n in num:
        totnota += n
        if n > maior_nota:
             maior_nota = n

        if n < menor_nota:
             menor_nota = n
    
    media = totnota / len(num)

    boletim ['Maior nota: '] = maior_nota
    boletim ['Menor nota: '] = menor_nota
    boletim ['Média: '] = media

    if sit == True:
        if media >= 7:
            boletim ['Situação:'] = 'Boa'
        elif media >= 5:
            boletim ['Situação:'] = 'Razoável'
        else:
            boletim ['Situação:'] = 'Ruim'
        
    return boletim


resp = notas(5.5, 9.5, 10, 6.5, sit=True)
print(resp)