lista = []


for c in range(5):
    num = int(input('Adicione um número: '))

    if c == 0 or num >= lista[-1]:
        lista.append(num)
        print('Número adicionado ao final da lista.')
    else:
        pos = 0

        while pos < len(lista):
            if num < lista[pos]:
                lista.insert(pos, num)
                print(f'Adicionado a posição {pos}°.')
                break
            pos += 1


print(lista)