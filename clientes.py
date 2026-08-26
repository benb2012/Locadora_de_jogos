def cadastrar_clientes(lista,nome, telefone):
    cliente = {"nome": nome,
                "telefone": telefone}
    lista.append(cliente)
def listar_clientes(lista):
    for indice,i in enumerate (lista):
        print(f"==Cliente {indice+1}==" )
        print(f"Nome: {i["nome"]}")
        print(f"Telefone: {i["telefone"]}")
        