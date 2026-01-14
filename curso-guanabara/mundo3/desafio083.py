while True:
    expressao = input('Digite a expressão: ')
    paren = []
    erro = False

    for ch in expressao:
        if ch == '(':
            paren.append('(')      
        elif ch == ')':
            if paren:
                paren.pop()       
            else:
                erro = True 
                break

    
    if not erro and len(paren) == 0:
        print('Expressão válida!')
    else:
        print('Expressão inválida!')

    
    while True:
        resp = input('Deseja testar outra expressão? [S/N]: ').strip().upper()
        if resp in ('S', 'N'):
            break
        print('Resposta inválida! Digite S ou N.')

    if resp == 'N':
        print('Encerrando programa...')
        break
