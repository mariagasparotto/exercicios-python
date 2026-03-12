def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

operacao = input("Digite a operação (+, -, *, /): ")

if operacao == "+":
    resultado = somar(a, b)

elif operacao == "-":
    resultado = subtrair(a, b)

elif operacao == "*":
    resultado = multiplicar(a, b)

elif operacao == "/":
    resultado = dividir(a, b)

print("Resultado:", resultado)