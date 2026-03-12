agenda = []

def criar_evento(titulo, data):
    agenda.append((titulo, data))

def listar_eventos():
    for evento in agenda:
        print("Título:", evento[0], "- Data:", evento[1])

titulo = input("Digite o título do evento: ")
data = input("Digite a data do evento: ")

criar_evento(titulo, data)

print("Eventos na agenda:")
listar_eventos()