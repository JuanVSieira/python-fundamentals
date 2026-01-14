def ficha(nome='unknown', gols=0):
    """Exibe a ficha de um jogador.

    Parâmetros:
        nome (str): Nome do jogador. Padrão: 'unknown'.
        gols (int): Quantidade de gols marcados. Padrão: 0.
    """
    print(f'{nome:<15}{gols:<5}')


jogador = input('Nome do jogador: ').strip().title()
if jogador == '':
    jogador = 'Unknown'

gols_marcados = input('Quantidade de gols na partida: ').strip()

if gols_marcados == '':
    quant_gols = 0
else:
    quant_gols = int(gols_marcados)


print(f'{"NOME":<15}{"GOLS":<5}')
ficha(jogador, quant_gols)
