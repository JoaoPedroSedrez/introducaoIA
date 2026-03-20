# Exercício 1 - Adicionar PIB da Turquia na lista
pib = [
    ["china", 23120],
    ["usa", 19360],
    ["india", 9447],
    ["japan", 5405],
    ["germany", 4150],
    ["russia", 4000],
    ["indonesia", 3243],
    ["brazil", 3219]
]

pib.append(["turkey", 2186])
print("Lista com Turquia adicionada:")
for pais in pib:
    print(f"  {pais[0]}: {pais[1]}")
