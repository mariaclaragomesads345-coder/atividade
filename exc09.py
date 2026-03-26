def somar(a, b):
    return a + b 
def subtrair(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0: return "Erro: divisão por zero"
    return a / b

print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")

op = int(input("Escolha a operação: "))
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

if op == 1:
    print("Resultado:", somar(n1, n2))
elif op == 2:
    print("Resultado:", subtrair(n1, n2))
elif op == 3:
    print("Resultado:", multiplicar(n1, n2))
elif op == 4:
    print("Resultado:", dividir(n1, n2))
else:
    print("Opção inválida")