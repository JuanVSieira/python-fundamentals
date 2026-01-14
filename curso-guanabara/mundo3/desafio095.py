jogadores = []

while True:
    dados = {}
    gols = []

    dados['nome'] = input('Nome do jogador: ').capitalize()
    partidas = int(input(f'Quantas partidas {dados["nome"]} jogou? '))
    dados['partidas'] = partidas

    for c in range(partidas):
        g = int(input(f'   Gols na {c+1}ª partida: '))
        gols.append(g)

    dados['gols'] = gols[:]
    dados['total'] = sum(gols)

    jogadores.append(dados)

    resp = input('Cadastrar outro jogador? [S/N]: ').strip().upper()
    if resp == 'N':
        break

print('-=' * 30)
print(f'{"COD":<5}{"NOME":<15}{"GOLS":<20}{"TOTAL"}')
print('-' * 50)

for i, jogador in enumerate(jogadores):
    print(f'{i:<5}{jogador["nome"]:<15}{str(jogador["gols"]):<20}{jogador["total"]}')

print('-=' * 30)

while True:
    cod = int(input('Mostrar dados de qual jogador? (999 para sair): '))

    if cod == 999:
        print('ENCERRANDO PROGRAMA...')
        break

    if cod < 0 or cod >= len(jogadores):
        print('Código inválido! Tente novamente.')
        continue

    jogador = jogadores[cod]

    print(f'\n--- Levantamento do jogador {jogador["nome"]} ---')
    for i, g in enumerate(jogador['gols']):
        print(f'   No jogo {i+1} fez {g} gol(s)')
    print('-' * 40)
