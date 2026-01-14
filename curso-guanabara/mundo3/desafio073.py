times_em_ordem = (
    "Palmeiras",      # 1
    "Flamengo",       # 2
    "Cruzeiro",       # 3
    "Mirassol",       # 4
    "Bahia",          # 5
    "Botafogo",       # 6
    "Fluminense",     # 7
    "São Paulo",      # 8
    "Atlético-MG",    # 9
    "Vasco",          # 10
    "RB Bragantino",  # 11
    "Ceará",          # 12
    "Corinthians",    # 13
    "Grêmio",         # 14
    "Internacional",  # 15
    "Vitória",        # 16
    "Santos",         # 17
    "Juventude",      # 18
    "Fortaleza",      # 19
    "Sport"           # 20
)

print("➡️  Primeiros 5 colocados:")
print(times_em_ordem[0:5])

print("\n➡️  Últimos 4 colocados:")
print(times_em_ordem[-4:])

print("\n➡️  Times em ordem alfabética:")
for time in sorted(times_em_ordem):
    print(time)

print("\n➡️  Posição do São Paulo:")
print(f"O São Paulo está na {times_em_ordem.index('São Paulo') + 1}ª posição.")
