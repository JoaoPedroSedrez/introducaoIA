s = "Curso de graduação Universidade Univille Campus - Joinville!"

# Exercício 1 - Extrair "Univille" e "Joinville"
univille = s[s.index("Univille"):s.index("Univille") + len("Univille")]
joinville = s[s.index("Joinville"):s.index("Joinville") + len("Joinville")]
print(f"Substring 1: {univille}")
print(f"Substring 2: {joinville}")

# Exercício 2 - Slicing [::-1]
print(f"\nString invertida: {s[::-1]}")
