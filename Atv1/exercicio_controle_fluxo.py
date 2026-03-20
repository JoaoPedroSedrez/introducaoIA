# Exercício 1 - Controle de fluxo condicional para IMC
peso = 75  # kg
altura = 1.75  # metros
imc = peso / altura ** 2

print(f"IMC = {imc:.2f}")

if imc < 16:
    print("Magreza grave")
elif 16 <= imc < 17:
    print("Magreza moderada")
elif 17 <= imc < 18.5:
    print("Magreza leve")
elif 18.5 <= imc < 25:
    print("Saudável")
elif 25 <= imc < 30:
    print("Sobrepeso")
elif 30 <= imc < 35:
    print("Obesidade Grau I")
elif 35 <= imc < 40:
    print("Obesidade Grau II (severa)")
else:
    print("Obesidade Grau III (mórbida)")
