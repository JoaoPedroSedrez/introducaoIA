import math
import calendar

# Exercício 1 - Cálculos com módulo math

# x = cos(pi/2) + sin(pi/2)
x = math.cos(math.pi / 2) + math.sin(math.pi / 2)
print(f"cos(pi/2) + sin(pi/2) = {x}")

# x = √3
x = math.sqrt(3)
print(f"√3 = {x}")

# x = log2(10)
x = math.log2(10)
print(f"log2(10) = {x}")

# Exercício 2 - Módulo calendar

# 2018 é um ano bissexto?
print(f"\n2018 é ano bissexto? {calendar.isleap(2018)}")

# Dia 22 de Maio de 1992 foi que dia da semana?
dia_semana = calendar.weekday(1992, 5, 22)
dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
print(f"22/05/1992 foi {dias[dia_semana]}")

# O mês de Julho de 2000 começou em que dia da semana?
dia_semana = calendar.weekday(2000, 7, 1)
print(f"Julho de 2000 começou em {dias[dia_semana]}")
