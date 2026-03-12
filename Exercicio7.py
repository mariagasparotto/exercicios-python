clima = {
    "sao paulo": "24°C e nublado",
    "bauru": "30°C e ensolarado",
    "curitiba": "18°C e chuvoso"
}

def buscar_clima(cidade):
    if cidade in clima:
        print("Clima:", clima[cidade])
    else:
        print("Cidade não encontrada")

cidade = input("Digite o nome da cidade: ")

buscar_clima(cidade)