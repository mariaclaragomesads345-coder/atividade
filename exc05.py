numero = int(input("Digite o número da tabuada: "))
limite = int(input("Digite até qual número deseja (ex: 20): "))
print(f"\nTabuada do {numero} até {limite}:\n")
for i in range(1, limite + 1):  # começa em 1 e vai até o limite escolhido
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")