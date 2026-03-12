def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5/9

temperatura = float(input("Digite a temperatura: "))
tipo = input("Digite C para Celsius ou F para Fahrenheit: ")

if tipo == "C":
    resultado = celsius_para_fahrenheit(temperatura)
    print("Temperatura em Fahrenheit:", resultado)

elif tipo == "F":
    resultado = fahrenheit_para_celsius(temperatura)
    print("Temperatura em Celsius:", resultado)