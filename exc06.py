frase = input("Digite uma frase: ").lower() 
conta_a = 0
conta_e = 0
conta_i = 0
conta_o = 0
conta_u = 0
for letra in frase:
    if letra in "aeiou":  # checa se é vogal
        if letra == "a":
            conta_a += 1
        elif letra == "e":
            conta_e += 1
        elif letra == "i":
            conta_i += 1
        elif letra == "o":
            conta_o += 1
        elif letra == "u":
            conta_u += 1
print("\nContagem de vogais:")
print(f"A: {conta_a}")
print(f"E: {conta_e}")
print(f"I: {conta_i}")
print(f"O: {conta_o}")
print(f"U: {conta_u}")