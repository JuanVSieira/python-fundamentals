
dados = dict()
score = list()
totgols = 0

dados['nome'] = str(input('Nome do jogador: ')).capitalize()
dados['partidas'] = int(input('Quantidade de partidas: '))

for c in range(dados['partidas']):
    gols = int(input(f'Gols marcados na {c + 1}° partida: '))

    totgols += gols

    score.append({
        'gols': gols
    })
    
dados['gols'] = score
print(f'O jogador {dados["nome"]} jogou {dados["partidas"]} partida(s) e totalizou {totgols} gol(s).')
print(f'A quantidade de gols em cada partida foi: ')

for i, v in enumerate(dados['gols']):
    print(f'{i + 1}° partida: {v["gols"]} marcado(s)')
