from random import randint

jogadores = list()

for j in range(4):
    nome = str(input(f'\n{j + 1 }° Jogador: '))

    print('{:=^50}'.format('='))
    print('{:^50}'.format(f'{nome.upper()} JOGANDO O DADO!!!'))
    print('O VALOR DO DADO FOI: ', end = '')

    num_dado = (randint(1, 6))
    print(num_dado)
    print('{:=^50}'.format('='))
    
    jogadores.append({
        'nome': nome,
        'dado': num_dado
    })

lista_final = sorted(jogadores, key=lambda x: x['dado'], reverse=True)

print()
print('{:-^50}'.format('-'))
print('{:^50}'.format('RESULTADOS EM ORDEM DECRESCENTE '))
print('{:-^50}'.format('-'))

for i, v in enumerate(lista_final):
    print(f'{i + 1}°= {v["nome"]:<8} DADO SORTEADO = {v["dado"]:<5}')
    

nome_vencedor = lista_final[0]["nome"]
dado_vencedor = lista_final[0]["dado"]

print()
print(f'O CAMPEÃO FOI {nome_vencedor} com o dado caindo em {dado_vencedor}!')
