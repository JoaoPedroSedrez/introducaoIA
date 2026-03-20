# Exercício 1 - Comparações com x = 7
x = 7
print(f"x = {x}")
print(f"x * 2 > 10? {x * 2 > 10}")
print(f"x / 3 < 5? {x / 3 < 5}")
print(f"x ** 2 == 49? {x ** 2 == 49}")

# Exercício 2 - Operadores lógicos com y = 3
print()
y = 3
print(f"y = {y}, x = {x}")
print(f"y < 10 and x > 10? {y < 10 and x > 10}")
print(f"y >= 3 or x == 8? {y >= 3 or x == 8}")
print(f"y != 4? {y != 4}")

# Exercício 3 - Verificar IMC
print()
peso = 75  # kg
altura = 1.75  # metros
imc = peso / altura ** 2
print(f"IMC = {imc:.2f}")

if imc < 16:
    print("Magreza grave")
elif imc < 17:
    print("Magreza moderada")
elif imc < 18.5:
    print("Magreza leve")
elif imc < 25:
    print("Saudável")
elif imc < 30:
    print("Sobrepeso")
elif imc < 35:
    print("Obesidade Grau I")
elif imc < 40:
    print("Obesidade Grau II (severa)")
else:
    print("Obesidade Grau III (mórbida)")
