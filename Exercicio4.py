produtos = {
    "notebook": 4500,
    "mouse": 80,
    "teclado": 150
}

def buscar_produto(nome_produto):
    if nome_produto in produtos:
        print("Preço:", produtos[nome_produto])
    else:
        print("Produto não encontrado")

produto = input("Digite o nome do produto: ")

buscar_produto(produto)