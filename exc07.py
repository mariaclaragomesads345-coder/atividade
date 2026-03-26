n = int(input("Digite a quantidade de números: "))
if n > 0:
    numeros = [float(input(f"Digite o {i+1}º número: ")) for i in range(n)]
    print(f"Maior: {max(numeros)}")
    print(f"Menor: {min(numeros)}")
    print(f"Média: {sum(numeros)/n:.2f}")
else:
    print("A quantidade deve ser maior que 0!")