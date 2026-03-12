estoque = {
    "notebook": 5,
    "mouse": 20,
    "teclado": 8
}

def buscar_produto(nome_produto):
    if nome_produto in estoque:
        return True
    else:
        return False

def verificar_estoque(nome_produto):
    if buscar_produto(nome_produto):
        print("Quantidade em estoque:", estoque[nome_produto])
    else:
        print("Produto não encontrado")

produto = input("Digite o nome do produto: ")

verificar_estoque(produto)