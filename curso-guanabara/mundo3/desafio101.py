from datetime import date


def voto(nascimento):
    """
    Exibe a situação de voto de acordo com a idade calculada.

    O tipo de voto pode ser: negado, obrigatório ou opcional.

    Parâmetro:
        nascimento (int): Ano de nascimento.

    Return:
        None
    """

    ano_atual = date.today().year
    idade = ano_atual - nascimento

    if idade < 0 or idade > 100:
        print('Idade inválida!')
    elif idade < 16:
        print(f'IDADE: {idade} = Voto negado')
    elif 18 <= idade < 65:
        print(f'IDADE: {idade} = Voto obrigatório')
    else:
        print(f'IDADE: {idade} = Voto opcional')


ano_nascimento = int(input('Ano de nascimento: '))
voto(ano_nascimento)
