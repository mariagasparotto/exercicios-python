def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

mensagem = input("Digite a conta: ")

partes = mensagem.split()

a = int(partes[2])
operacao = partes[3]
b = int(partes[4].replace("?", ""))

if operacao == "+":
    resultado = somar(a, b)

elif operacao == "*":
    resultado = multiplicar(a, b)

print("Resultado:", resultado)