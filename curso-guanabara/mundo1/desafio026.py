phrase = str(input('Digite uma frase: ')).strip().upper()

print(f"A letra A aparece {phrase.count('A')} vezes.")

print(f"A primeira letra A aparece na posição {phrase.find('A') + 1}.")

print(f"A última letra A aparece na posição {phrase.rfind('A') + 1}.")

# phrase = str(input('Digite uma frase: ')).strip()

# print(f"A letra A aparece {phrase.upper().count('A')} vezes.")9
# print(f"A primeira letra A aparece na posição {phrase.upper().find('A') + 1}.")
# print(f"A última letra A aparece na posição {phrase.upper().rfind('A') + 1}.")
